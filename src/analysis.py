"""Pre-registered tests H1 to H3 from DESIGN.md."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl
import statsmodels.api as sm
import statsmodels.formula.api as smf

RNG = np.random.default_rng(20261217)
D = sys.argv[1]
MIN_SNAPS = 50

def load():
    R = lambda f: pl.read_csv(f"{D}/{f}", null_values=["NA", ""], infer_schema_length=100000).to_pandas()
    players, cr = R("players.csv"), R("combine_results.csv")
    bend = pd.read_parquet("cache/bend_players.parquet")
    rush = pd.read_parquet("cache/rush_plays.parquet")
    P = (players.merge(cr.drop(columns="draft_year"), on="nfl_id").merge(bend.drop(columns="draft_year"), on="nfl_id"))
    P["pick"] = P.draft_overall_pick.fillna(260.0); P["log_pick"] = np.log(P.pick)
    for c in ["forty", "ten_yd_split"]:
        P[c + "_miss"] = P[c].isna().astype(int); P[c + "_f"] = P[c].fillna(P[c].median())
    return P, rush

def player_table(P, rush, season_types=("REG",), rookie_only=False, align=None):
    r = rush[rush.season_type.isin(season_types)].merge(P[["nfl_id", "draft_year"]], on="nfl_id")
    if rookie_only: r = r[r.season == r.draft_year]
    if align: r = r[r.lined_up_position == align]
    r = r.assign(edge=(r.lined_up_position == "EDGE").astype(int))
    a = r.groupby("nfl_id").agg(snaps=("corner", "size"), corner=("corner", "mean"), edge_share=("edge", "mean"), pressures=("pressure", "sum"),
                                press_rate=("pressure", "mean"), quick=("quick_pressure", lambda s: (s == 1).mean()), sacks=("sack", "sum"),
                                burst=("burst", "mean"), s_max=("s_max", "mean"), getoff=("player_get_off", "mean")).reset_index()
    return P.merge(a, on="nfl_id"), r

def z(v, w=None):
    v = np.asarray(v, float)
    if w is None: return (v - np.nanmean(v)) / np.nanstd(v)
    m = np.average(v, weights=w); s = np.sqrt(np.average((v - m) ** 2, weights=w)); return (v - m) / s

def wls_coef(T, y, x, controls):
    X = sm.add_constant(pd.concat([T[[x]].apply(z), T[controls]], axis=1).astype(float))
    return sm.WLS(z(T[y]), X, weights=T.snaps).fit()

def h1(T, y="corner", x="bend", controls=("combine_weight", "edge_share", "c2024", "c2025"), nboot=5000, nperm=10000):
    T = T.dropna(subset=[x, y]).copy(); controls = list(controls)
    T["c2024"] = (T.draft_year == 2024).astype(float); T["c2025"] = (T.draft_year == 2025).astype(float)
    fit = wls_coef(T, y, x, controls); b = fit.params[x]
    idx = np.arange(len(T)); boots = []
    for _ in range(nboot):
        S = T.iloc[RNG.choice(idx, len(idx))]
        try: boots.append(wls_coef(S, y, x, controls).params[x])
        except Exception: pass
    # Freedman-Lane permutation
    Xc = sm.add_constant(T[controls].astype(float)); yz = z(T[y]); w = T.snaps.values
    red = sm.WLS(yz, Xc, weights=w).fit(); fitted, resid = red.fittedvalues.values, red.resid.values
    Xf = sm.add_constant(pd.concat([T[[x]].apply(z), T[controls]], axis=1).astype(float))
    tobs = sm.WLS(yz, Xf, weights=w).fit().tvalues[x]; cnt = 0
    for _ in range(nperm):
        yp = fitted + RNG.permutation(resid)
        if abs(sm.WLS(yp, Xf, weights=w).fit().tvalues[x]) >= abs(tobs): cnt += 1
    raw = np.corrcoef(T[x], T[y])[0, 1]
    return dict(n=len(T), beta=float(b), ci=[float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))],
                p_perm=(cnt + 1) / (nperm + 1), p_ols=float(fit.pvalues[x]), raw_r=float(raw), r2_full=float(fit.rsquared), r2_controls=float(red.rsquared))

def h2(r, P, x="bend", y="pressure", extra=""):
    d = r.merge(P[["nfl_id", x, "combine_weight", "log_pick"]], on="nfl_id").dropna(subset=[x])
    d["xz"] = (d[x] - P[x].mean()) / P[x].std()
    d["blitz"] = d.blitzing.fillna(False).astype(int); d["wz"] = (d.combine_weight - 270) / 30
    edge = "edge + " if d.edge.nunique() > 1 else ""
    blitz = "blitz + " if d.blitz.nunique() > 1 else ""
    f = f"{y} ~ xz + {edge}{blitz}C(down) + np.log(yards_to_go.clip(1, 30)) + wz + log_pick" + extra
    m = smf.glm(f, d, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": d.nfl_id})
    b, se = m.params["xz"], m.bse["xz"]
    return dict(n_players=int(d.nfl_id.nunique()), n_snaps=len(d), events=int(d[y].sum()), odds_ratio=float(np.exp(b)),
                ci=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], p=float(m.pvalues["xz"]), base_rate=float(d[y].mean()))

def loco_corner(T, with_bend, base=("combine_weight", "forty_f", "forty_miss", "ten_yd_split_f", "log_pick"), y="corner"):
    T = T.dropna(subset=["bend", y]); cols = list(base) + (["bend"] if with_bend else [])
    pred = pd.Series(index=T.index, dtype=float); mean_pred = pd.Series(index=T.index, dtype=float)
    for yr in sorted(T.draft_year.unique()):
        tr, te = T[T.draft_year != yr], T[T.draft_year == yr]
        m = sm.WLS(tr[y], sm.add_constant(tr[cols].astype(float)), weights=tr.snaps).fit()
        pred[te.index] = m.predict(sm.add_constant(te[cols].astype(float), has_constant="add")); mean_pred[te.index] = np.average(tr[y], weights=tr.snaps)
    return T, pred, mean_pred

def oos_r2(T, pred, mean_pred, y="corner"):
    w = T.snaps; return float(1 - np.sum(w * (T[y] - pred) ** 2) / np.sum(w * (T[y] - mean_pred) ** 2))

def h3_corner(T, nboot=2000, **kw):
    y = kw.get("y", "corner")
    T0, p0, mp = loco_corner(T, False, **kw); _, p1, _ = loco_corner(T, True, **kw)
    r0, r1 = oos_r2(T0, p0, mp, y), oos_r2(T0, p1, mp, y)
    d = []
    ids = T0.index.values
    for _ in range(nboot):
        S = T0.loc[RNG.choice(ids, len(ids))].reset_index(drop=True)
        try:
            Sa, q0, m0 = loco_corner(S, False, **kw); _, q1, _ = loco_corner(S, True, **kw); d.append(oos_r2(Sa, q1, m0, y) - oos_r2(Sa, q0, m0, y))
        except Exception: pass
    return dict(n=len(T0), oos_r2_base=r0, oos_r2_with_bend=r1, delta=r1 - r0, delta_ci=[float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))])

def h3_pressure(r, P, nboot=300):
    d = r.merge(P[["nfl_id", "bend", "combine_weight", "log_pick", "forty_f", "forty_miss", "ten_yd_split_f", "draft_year"]].rename(columns={"draft_year": "cls"}), on="nfl_id").dropna(subset=["bend"])
    d["blitz"] = d.blitzing.fillna(False).astype(int); d["lyd"] = np.log(d.yards_to_go.clip(1, 30))
    base = "pressure ~ edge + blitz + C(down) + lyd + combine_weight + forty_f + forty_miss + ten_yd_split_f + log_pick"
    def run(d):
        ll = {}
        for name, f in [("base", base), ("bend", base + " + bend")]:
            tot = 0.0
            for yr in (2023, 2024, 2025):
                tr, te = d[d.cls != yr], d[d.cls == yr]
                p = smf.glm(f, tr, family=sm.families.Binomial()).fit().predict(te).clip(1e-6, 1 - 1e-6)
                tot += -(te.pressure * np.log(p) + (1 - te.pressure) * np.log(1 - p)).sum()
            ll[name] = tot / len(d)
        return ll
    ll = run(d); ids = d.nfl_id.unique(); grp = {k: v for k, v in d.groupby("nfl_id")}; deltas = []
    for _ in range(nboot):
        S = pd.concat([grp[i] for i in RNG.choice(ids, len(ids))], ignore_index=True)
        try:
            l = run(S); deltas.append(l["bend"] - l["base"])
        except Exception: pass
    return dict(n_snaps=len(d), logloss_base=ll["base"], logloss_with_bend=ll["bend"], delta=ll["bend"] - ll["base"],
                delta_ci=[float(np.percentile(deltas, 2.5)), float(np.percentile(deltas, 97.5))])

if __name__ == "__main__":
    P, rush = load(); T, r = player_table(P, rush); T.to_parquet("cache/player_table.parquet")
    Tm = T[T.snaps >= MIN_SNAPS]
    out = {"n_dl_with_bend": int(P.bend.notna().sum()), "n_with_rush_snaps": int(len(T)), "n_min_snaps": int(len(Tm))}
    out["H1"] = h1(Tm)
    out["H2"] = h2(r, P)
    ps = sorted([("H1", out["H1"]["p_perm"]), ("H2", out["H2"]["p"])], key=lambda t: t[1])
    out["holm"] = {ps[0][0]: min(1, 2 * ps[0][1]), ps[1][0]: min(1, max(2 * ps[0][1], ps[1][1]))}
    out["H3_corner"] = h3_corner(Tm)
    out["H3_pressure"] = h3_pressure(r, P)
    json.dump(out, open("results/primary.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
