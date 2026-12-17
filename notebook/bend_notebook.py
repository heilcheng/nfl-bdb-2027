# %% [markdown]
# # The Bend Mirage: code and appendix
#
# This notebook reproduces every number, table and figure in my NFL Big Data Bowl 2027 writeup from the raw competition files.
# The design, including the tests I fixed before looking at any NFL outcome and the three amendments I made afterwards,
# is in `DESIGN.md` in the linked repository, with commit timestamps.
#
# Sections: 1 setup, 2 kinematics, 3 Combine measures, 4 game measures, 5 player table, 6 tests, 7 results, 8 figures, 9 robustness.

# %%
import os, glob, json, warnings
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd, polars as pl
import patsy
import statsmodels.api as sm, statsmodels.formula.api as smf
from scipy.signal import savgol_filter
from scipy import stats
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold
import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.collections import LineCollection
from matplotlib.colors import LinearSegmentedColormap, Normalize

def find_data():
    if os.environ.get("BDB_DATA"): return os.environ["BDB_DATA"]
    hits = glob.glob("/kaggle/input/**/combine_tracking.csv", recursive=True)
    return os.path.dirname(hits[0])

D = find_data()
OUT = os.environ.get("BDB_OUT", "/kaggle/working" if os.path.isdir("/kaggle/working") else ".")
FIG = os.path.join(OUT, "figures"); os.makedirs(FIG, exist_ok=True)
FAST = os.environ.get("BDB_FAST") == "1"          # fewer resamples for a quick local check
NBOOT, NPERM = (300, 500) if FAST else (3000, 5000)
RNG = np.random.default_rng(20261217)
MIN_SNAPS = 50
G_YD = 9.80665 / 0.9144                          # one g in yards per second squared
rd_csv = lambda f: pl.read_csv(f"{D}/{f}", null_values=["NA", ""], infer_schema_length=200000).to_pandas()
players, combine, games = rd_csv("players.csv"), rd_csv("combine_results.csv"), rd_csv("games.csv")
ct = rd_csv("combine_tracking.csv")
ct = ct[ct.entity_type == "PLAYER"].sort_values(["event_id", "time"])
DL = combine[combine.combine_position == "DL"]
print(len(players), "players,", len(DL), "in the defensive line group,", ct.event_id.nunique(), "tracked Combine attempts")

# %% [markdown]
# ## 2. Kinematics
# Positions are differentiated with a Savitzky-Golay filter (7 frames, quadratic). I do not use the provided `a` (it is a magnitude)
# or `dis` (its units differ between files). Lateral acceleration is the part of acceleration perpendicular to velocity; forward
# acceleration is the part along it. "Sustained" means a rolling mean over 0.5 s unless stated.

# %%
def kinematics(x, y, dt=0.1, win=7, poly=2):
    x = np.asarray(x, float); y = np.asarray(y, float)
    if len(x) < win:
        z = np.full(len(x), np.nan); return z, z, z
    vx = savgol_filter(x, win, poly, deriv=1, delta=dt); vy = savgol_filter(y, win, poly, deriv=1, delta=dt)
    ax = savgol_filter(x, win, poly, deriv=2, delta=dt); ay = savgol_filter(y, win, poly, deriv=2, delta=dt)
    s = np.hypot(vx, vy); ss = np.where(s < 1e-6, np.nan, s)
    return s, (vx * ax + vy * ay) / ss, (vx * ay - vy * ax) / ss       # speed, forward accel, lateral accel (+ is a left turn)

def rolling_mean(v, k):
    v = np.asarray(v, float)
    if len(v) < k: return np.full(len(v), np.nan)
    c = np.convolve(np.nan_to_num(v), np.ones(k) / k, mode="same")
    c[np.convolve(np.isnan(v).astype(float), np.ones(k), mode="same") > 0] = np.nan
    h = k // 2; c[:h] = np.nan; c[len(c) - h:] = np.nan
    return c

# %% [markdown]
# ## 3. Combine measures
# **Bend**: peak sustained lateral acceleration on four turns (pass-rush drill left and right arcs, hoop drill left and right loops),
# each z-scored within draft year, averaged. **Top speed** and **burst** come from the 40-yard dash trace.
# **Drill speed** predicts a player's 40-yard top speed from his top speeds in six position drills, so it exists for players who skipped the 40.

# %%
def turn_peaks():
    d = ct[ct.drill_name.isin(["PASS_RUSH_DRILL", "RUN_THE_HOOP_DRILL"]) & ct.nfl_id.isin(DL.nfl_id)]
    rows = []
    for e, g in d.groupby("event_id"):
        s, at, an = kinematics(g.x.values, g.y.values); m5 = rolling_mean(an, 5)
        L, R = np.nanmax(m5), -np.nanmin(m5); b = dict(event_id=e, nfl_id=int(g.nfl_id.iloc[0]), draft_year=int(g.draft_year.iloc[0]))
        if g.drill_name.iloc[0] == "PASS_RUSH_DRILL": rows.append(dict(b, turn="pr_L" if L > R else "pr_R", peak=max(L, R)))
        else: rows += [dict(b, turn="hoop_L", peak=L), dict(b, turn="hoop_R", peak=R)]
    return pd.DataFrame(rows)

TURNS = ["pr_L", "pr_R", "hoop_L", "hoop_R"]
tp = turn_peaks()
bend = tp.groupby(["nfl_id", "draft_year", "turn"]).peak.mean().unstack("turn").reset_index()
zt = bend[TURNS].copy()
for t in TURNS: zt[t] = bend.groupby("draft_year")[t].transform(lambda v: (v - v.mean()) / v.std())
bend["n_turns"] = zt.notna().sum(axis=1)
bend["bend"] = zt.mean(axis=1).where(bend.n_turns >= 2)
bend["bend_g"] = bend[TURNS].mean(axis=1) / G_YD
rel = {}
x = bend[["pr_L", "pr_R"]].dropna(); rel["arc_left_vs_right"] = (np.corrcoef(x.pr_L, x.pr_R)[0, 1], len(x))
x = bend[TURNS].dropna(); zz = (x - x.mean()) / x.std(); rel["alpha_four_turns"] = (4 / 3 * (1 - zz.var().sum() / zz.sum(axis=1).var()), len(x))
x = bend.assign(pr=bend[["pr_L", "pr_R"]].mean(axis=1)).merge(DL[["nfl_id", "three_cone"]]).dropna(subset=["pr", "three_cone"])
rel["arc_vs_three_cone"] = (np.corrcoef(x.pr, x.three_cone)[0, 1], len(x))
print({k: (round(v[0], 2), v[1]) for k, v in rel.items()})

def forty_traits():
    rows = []
    for e, g in ct[(ct.drill_name == "FORTY_YARD_DASH") & ct.nfl_id.isin(DL.nfl_id)].groupby("event_id"):
        s, at, an = kinematics(g.x.values, g.y.values)
        rows.append(dict(nfl_id=int(g.nfl_id.iloc[0]), draft_year=int(g.draft_year.iloc[0]), c_vmax=np.nanmax(s), c_burst=np.nanmax(rolling_mean(at, 10))))
    rep = pd.DataFrame(rows); rep["k"] = rep.groupby("nfl_id").cumcount()
    w = rep.pivot(index="nfl_id", columns="k", values=["c_vmax", "c_burst"])
    for m in ("c_vmax", "c_burst"):
        xx = w[m][[0, 1]].dropna(); rel["rep_" + m] = (np.corrcoef(xx[0], xx[1])[0, 1], len(xx))
    t = rep.groupby(["nfl_id", "draft_year"])[["c_vmax", "c_burst"]].mean().reset_index()
    for c in ("c_vmax", "c_burst"): t[c + "_z"] = t.groupby("draft_year")[c].transform(lambda v: (v - v.mean()) / v.std())
    return t.drop(columns="draft_year")
forty = forty_traits()

def drill_speed():
    d = ct[(ct.drill_type == "SKILL_DRILLS_DL") & ct.nfl_id.isin(DL.nfl_id)]
    rows = [dict(nfl_id=int(g.nfl_id.iloc[0]), drill=g.drill_name.iloc[0], v=np.nanmax(kinematics(g.x.values, g.y.values)[0])) for e, g in d.groupby("event_id")]
    W = pd.DataFrame(rows).groupby(["nfl_id", "drill"]).v.mean().unstack(); keep = [c for c in W.columns if W[c].notna().mean() > 0.85]
    X = DL.set_index("nfl_id")[["combine_weight", "draft_year"]].join(W[keep]).join(forty.set_index("nfl_id")[["c_vmax"]])
    Xd = X[keep].fillna(X[keep].mean())
    base = np.column_stack([X.combine_weight, X.draft_year == 2024, X.draft_year == 2025]).astype(float)
    A = {"weight_only": base, "weight_plus_drills": np.hstack([base, Xd.values])}
    A = {k: (v - v.mean(0)) / v.std(0) for k, v in A.items()}
    ran = X.c_vmax.notna().values; y = X.c_vmax.values; idx = np.where(ran)[0]; res = {"drills": keep, "n_ran": int(ran.sum()), "n_skipped": int((~ran).sum())}
    for name, Am in A.items():
        P_ = []
        for seed in range(20):
            p = np.full(len(X), np.nan)
            for tr, te in KFold(5, shuffle=True, random_state=seed).split(idx):
                p[idx[te]] = RidgeCV(alphas=np.logspace(-2, 3, 30)).fit(Am[idx[tr]], y[idx[tr]]).predict(Am[idx[te]])
            P_.append(p)
        ps = np.nanmean(P_, axis=0)
        res[name] = dict(cv_r2=float(1 - np.nansum((y[ran] - ps[ran]) ** 2) / np.sum((y[ran] - y[ran].mean()) ** 2)), rmse=float(np.sqrt(np.nanmean((y[ran] - ps[ran]) ** 2))))
        ps[~ran] = RidgeCV(alphas=np.logspace(-2, 3, 30)).fit(Am[ran], y[ran]).predict(Am[~ran]); X["pred_" + name] = ps
    X["drill_speed"] = X.pred_weight_plus_drills; X["ran_forty"] = ran
    X["drill_speed_z"] = X.groupby("draft_year").drill_speed.transform(lambda v: (v - v.mean()) / v.std())
    return X.reset_index()[["nfl_id", "drill_speed", "drill_speed_z", "ran_forty", "pred_weight_only"]], res
dspeed, dspeed_cv = drill_speed()
print(dspeed_cv)

# %% [markdown]
# ## 4. Game measures
# For every pass-rush snap I take the rusher's own tracking from the snap to the throw, sack, or 5 seconds, and compute the same
# quantities as at the Combine: peak sustained lateral acceleration (in-game cornering) and peak sustained forward acceleration (burst).
# Game top speed is the 97.5th percentile of a player's single-play top speeds (it does not grow with playing time, unlike a "fastest five" average).
#
# Two snap definitions are carried through: the host's (a dropback on which `blitzing` is True) and the one I fixed first (any snap with a get-off time).

# %%
pp = rd_csv("player_play.csv").merge(games[["game_id", "season", "season_type", "week"]], on="game_id")
rush_all = pp[pp.player_get_off.notna() & (pp.season_type == "REG") & pp.lined_up_position.isin(["EDGE", "INTERIOR_LINE"]) & pp.nfl_id.isin(DL.nfl_id)].copy()
END = ["pass_forward", "qb_sack", "qb_strip_sack", "run", "fumble"]

def rush_window(d):
    ev = d.event.values; sn = np.where(ev == "ball_snap")[0]
    if len(sn) == 0: return None
    i0 = sn[0]; e = np.where(np.isin(ev, END) & (np.arange(len(ev)) > i0))[0]
    i1 = min(e[0] if len(e) else len(d) - 1, i0 + 50)
    return (i0, i1) if i1 - i0 >= 8 else None

def per_play(d):
    w = rush_window(d)
    if w is None: return None
    i0, i1 = w; s, at, an = kinematics(d.x.values, d.y.values); seg = slice(i0, i1 + 1); m5 = rolling_mean(an, 5)[seg]
    if np.all(np.isnan(m5)): return None
    return dict(corner=float(np.nanmax(np.abs(m5))), corner_L=float(np.nanmax(m5)), corner_R=float(-np.nanmin(m5)), burst=float(np.nanmax(rolling_mean(at, 5)[seg])))

keys = pl.from_pandas(rush_all[["game_id", "play_id", "nfl_id"]]); rows = []; smax = []
for yr in (2023, 2024, 2025):
    lf = pl.scan_csv(f"{D}/game_tracking_{yr}.csv", null_values=["NA", ""], infer_schema_length=200000)
    smax.append(lf.group_by(["game_id", "play_id", "nfl_id"]).agg(pl.col("s").max().alias("smax")).collect())
    t = lf.join(keys.lazy(), on=["game_id", "play_id", "nfl_id"], how="inner").select("game_id", "play_id", "nfl_id", "time", "x", "y", "event").sort(["game_id", "play_id", "nfl_id", "time"]).collect().to_pandas()
    for (g_, p_, n_), d in t.groupby(["game_id", "play_id", "nfl_id"], sort=False):
        r_ = per_play(d)
        if r_: rows.append(dict(game_id=g_, play_id=p_, nfl_id=n_, **r_))
    del t
rush = pd.DataFrame(rows).merge(rush_all, on=["game_id", "play_id", "nfl_id"])
rush["pressure"] = rush.time_to_pressure.notna().astype(int); rush["edge"] = (rush.lined_up_position == "EDGE").astype(int)
rush["host_def"] = (rush.blitzing == True) & rush.pass_result.notna()
pm = pl.concat(smax).to_pandas().merge(games[["game_id", "season_type"]], on="game_id"); pm = pm[(pm.season_type == "REG") & (pm.smax < 13.5)]
gspeed = pm.groupby("nfl_id").smax.agg(g_p975=lambda s: s.quantile(0.975), g_plays="size").reset_index()
gspeed["g_top5"] = gspeed.nfl_id.map(pm.sort_values("smax", ascending=False).groupby("nfl_id").head(5).groupby("nfl_id").smax.mean())
gspeed.loc[gspeed.g_plays < 100, "g_p975"] = np.nan
print(len(rush), "rush snaps with a get-off time;", int(rush.host_def.sum()), "under the host definition; pressure rate", round(rush[rush.host_def].pressure.mean(), 3))

# %% [markdown]
# ## 5. Player table

# %%
P = (DL.merge(players.drop(columns="draft_year"), on="nfl_id").merge(bend.drop(columns="draft_year"), on="nfl_id", how="left")
       .merge(forty, on="nfl_id", how="left").merge(dspeed, on="nfl_id", how="left").merge(gspeed, on="nfl_id", how="left"))
P["log_pick"] = np.log(P.draft_overall_pick.fillna(260.0))

def player_table(R):
    a = R.groupby("nfl_id").agg(snaps=("corner", "size"), corner=("corner", "mean"), burst=("burst", "mean"), edge_share=("edge", "mean"),
                                press_rate=("pressure", "mean"), pressures=("pressure", "sum"), sacks=("sack", "sum")).reset_index()
    T = P.merge(a, on="nfl_id"); T["c2024"] = (T.draft_year == 2024) * 1.0; T["c2025"] = (T.draft_year == 2025) * 1.0
    return T
T_host, T_get = player_table(rush[rush.host_def]), player_table(rush)
print("players with 50 or more pass-rush snaps:", (T_host.snaps >= MIN_SNAPS).sum(), "(host definition),", (T_get.snaps >= MIN_SNAPS).sum(), "(get-off definition)")

# %% [markdown]
# ## 6. Tests
# - **Carry-over**: player-level weighted regression of the game measure on the Combine measure (both standardized), controlling for Combine weight,
#   share of snaps at edge, and draft class; weights are pass-rush snaps; players with 50 or more snaps. Player bootstrap for the interval,
#   Freedman-Lane permutation for the p-value. I also report the partial correlation, which is easier to read.
# - **Pressure**: snap-level logistic regression of pressure on the Combine measure with alignment, down, distance, weight and log draft pick,
#   standard errors clustered by player.
# - **Leave one draft class out**: fit on two classes, predict the third, with and without the Combine measure.

# %%
CTRL = ["combine_weight", "edge_share", "c2024", "c2025"]
zs = lambda v: (v - np.mean(v)) / np.std(v)

def carry(T, x, y, controls=CTRL, nboot=None, nperm=None):
    nboot = nboot or NBOOT; nperm = nperm or NPERM
    T = T[T.snaps >= MIN_SNAPS].dropna(subset=[x, y]).reset_index(drop=True); controls = [c for c in controls if T[c].nunique() > 1]
    def fit(S, yy=None):
        X = sm.add_constant(pd.concat([S[[x]].apply(zs), S[controls]], axis=1).astype(float))
        return sm.WLS(zs(S[y]) if yy is None else yy, X, weights=S.snaps).fit()
    def part(S):
        C = sm.add_constant(S[controls].astype(float)); w = S.snaps
        rx, ry = sm.WLS(S[x], C, weights=w).fit().resid, sm.WLS(S[y], C, weights=w).fit().resid
        c = np.cov(rx, ry, aweights=w); return c[0, 1] / np.sqrt(c[0, 0] * c[1, 1])
    f0 = fit(T); bs = []
    for _ in range(nboot):
        S = T.iloc[RNG.choice(len(T), len(T))]
        try: bs.append((fit(S).params[x], part(S)))
        except Exception: pass
    bs = np.array(bs)
    red = sm.WLS(zs(T[y]), sm.add_constant(T[controls].astype(float)), weights=T.snaps).fit(); cnt = 0
    for _ in range(nperm):
        if abs(fit(T, red.fittedvalues.values + RNG.permutation(red.resid.values)).tvalues[x]) >= abs(f0.tvalues[x]): cnt += 1
    return dict(n=len(T), raw_r=float(np.corrcoef(T[x], T[y])[0, 1]), beta=float(f0.params[x]), beta_ci=[float(np.percentile(bs[:, 0], 2.5)), float(np.percentile(bs[:, 0], 97.5))],
                partial_r=float(part(T)), partial_ci=[float(np.percentile(bs[:, 1], 2.5)), float(np.percentile(bs[:, 1], 97.5))], p=(cnt + 1) / (nperm + 1), r2_controls=float(red.rsquared))

def pressure_model(R, x, y="pressure", extra="", Pt=None, pick=True):
    Pt = P if Pt is None else Pt
    d = R.merge(Pt[["nfl_id", x, "combine_weight", "log_pick"]], on="nfl_id").dropna(subset=[x])
    d["xz"] = (d[x] - Pt[x].mean()) / Pt[x].std(); d["wz"] = (d.combine_weight - 270) / 30
    f = f"{y} ~ xz + " + ("edge + " if d.edge.nunique() > 1 else "") + "C(down) + np.log(yards_to_go.clip(1, 30)) + wz" + (" + log_pick" if pick else "") + extra
    m = smf.glm(f, d, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": d.nfl_id}); b, se = m.params["xz"], m.bse["xz"]
    return dict(n_players=int(d.nfl_id.nunique()), n_snaps=len(d), odds_ratio=float(np.exp(b)), ci=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], p=float(m.pvalues["xz"]))

def loco(T, x, y, base=("combine_weight", "log_pick", "edge_share"), nboot=None):
    nboot = nboot or max(200, NBOOT // 3)
    T = T[T.snaps >= MIN_SNAPS].dropna(subset=[x, y]).reset_index(drop=True)
    def r2(S, cols):
        num = den = 0.0
        for yr in (2023, 2024, 2025):
            tr, te = S[S.draft_year != yr], S[S.draft_year == yr]
            if len(te) == 0: continue
            m = sm.WLS(tr[y], sm.add_constant(tr[cols].astype(float)), weights=tr.snaps).fit(); p = m.predict(sm.add_constant(te[cols].astype(float), has_constant="add"))
            num += np.sum(te.snaps * (te[y] - p) ** 2); den += np.sum(te.snaps * (te[y] - np.average(tr[y], weights=tr.snaps)) ** 2)
        return 1 - num / den
    b0, b1 = r2(T, list(base)), r2(T, list(base) + [x]); d = []
    for _ in range(nboot):
        S = T.iloc[RNG.choice(len(T), len(T))].reset_index(drop=True)
        try: d.append(r2(S, list(base) + [x]) - r2(S, list(base)))
        except Exception: pass
    return dict(n=len(T), r2_base=float(b0), r2_with=float(b1), delta=float(b1 - b0), delta_ci=[float(np.percentile(d, 2.5)), float(np.percentile(d, 97.5))])

# %% [markdown]
# ## 7. Results
# Four Combine measures, each paired with the matching game measure. Bend was the pre-registered primary. Burst and top speed were fixed in
# Amendment 1 and drill speed in Amendment 2, each before its link to NFL data was computed.

# %%
PAIRS = [("Bend", "bend", "corner"), ("Burst", "c_burst_z", "burst"), ("Top speed (40)", "c_vmax_z", "g_p975"), ("Drill speed", "drill_speed_z", "g_p975")]
res = {}
for tag, T, R in [("host", T_host, rush[rush.host_def]), ("getoff", T_get, rush)]:
    o = {}
    for name, x, y in PAIRS:
        o[name] = dict(carry=carry(T, x, y), pressure=pressure_model(R, x), loco=loco(T, x, y))
    o["Top speed, fastest-five game measure (fixed first, biased by playing time)"] = dict(carry=carry(T, "c_vmax_z", "g_top5"))
    ps = {(n, k): o[n][k]["p"] for n in ("Bend", "Burst", "Top speed (40)", "Drill speed") for k in ("carry", "pressure")}
    srt = sorted(ps.items(), key=lambda t: t[1]); run = 0
    for i, (k, v) in enumerate(srt): run = max(run, min(1, (len(srt) - i) * v)); o[k[0]][k[1]]["p_holm"] = run
    res[tag] = o
OFFICIAL = [("40-yard dash", "forty", -1), ("10-yard split", "ten_yd_split", -1), ("3-cone", "three_cone", -1), ("Short shuttle", "short_shuttle", -1), ("Vertical jump", "vertical", 1), ("Broad jump", "broad_jump", 1)]
official = {lab: pressure_model(rush[rush.host_def], "sw", Pt=P.assign(sw=sg * P[c])) for lab, c, sg in OFFICIAL}
fmt = lambda c: f"{c[0]:.2f} to {c[1]:.2f}"
tab = pd.DataFrame([dict(measure=n, players=v["carry"]["n"], raw_r=round(v["carry"]["raw_r"], 2), adjusted_partial_r=round(v["carry"]["partial_r"], 2), partial_r_95=fmt(v["carry"]["partial_ci"]),
                         carry_p=round(v["carry"]["p"], 3), pressure_odds_ratio=round(v["pressure"]["odds_ratio"], 2), or_95=fmt(v["pressure"]["ci"]), pressure_p=round(v["pressure"]["p"], 3),
                         loco_delta_r2=round(v["loco"]["delta"], 3), loco_95=fmt(v["loco"]["delta_ci"])) for n, v in res["host"].items() if "pressure" in v])
print(tab.to_string(index=False))
print("\nSame tests under the snap definition I fixed first:")
print(pd.DataFrame([dict(measure=n, players=v["carry"]["n"], raw_r=round(v["carry"]["raw_r"], 2), adjusted_partial_r=round(v["carry"]["partial_r"], 2), partial_r_95=fmt(v["carry"]["partial_ci"]),
                         pressure_odds_ratio=round(v["pressure"]["odds_ratio"], 2), or_95=fmt(v["pressure"]["ci"])) for n, v in res["getoff"].items() if "pressure" in v]).to_string(index=False))
print("\nTop speed with the fastest-five game measure:", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in res["host"]["Top speed, fastest-five game measure (fixed first, biased by playing time)"]["carry"].items() if k in ("beta", "partial_r", "n")})
print("\nOfficial Combine numbers against pressure (odds ratio per SD in the better direction):")
print(pd.DataFrame([dict(test=k, players=v["n_players"], odds_ratio=round(v["odds_ratio"], 2), ci=fmt(v["ci"]), p=round(v["p"], 3)) for k, v in official.items()]).to_string(index=False))

# %%
# Supporting numbers
Tm = T_host[T_host.snaps >= MIN_SNAPS]; Rh = rush[rush.host_def]
sup = {}
sup["optout"] = dict(n=len(P), no_three_cone=float(P.three_cone.isna().mean()), no_shuttle=float(P.short_shuttle.isna().mean()), no_forty=float(P.forty.isna().mean()), has_bend=float(P.bend.notna().mean()))
sup["r2_combine_on_weight"] = {c: float(smf.ols(f"{c} ~ combine_weight", P.dropna(subset=[c])).fit().rsquared) for c in ("bend", "c_burst", "c_vmax")}
sup["r2_game_on_weight_alignment"] = {c: float(smf.wls(f"{c} ~ combine_weight + edge_share", Tm.dropna(subset=[c]), weights=Tm.dropna(subset=[c]).snaps).fit().rsquared) for c in ("corner", "burst", "g_p975")}
h = Rh.assign(h=pd.factorize(Rh.game_id)[0] % 2).groupby(["nfl_id", "h"]).agg(c=("corner", "mean"), b=("burst", "mean"), p=("pressure", "mean"), n=("corner", "size")).unstack()
k = (h["n"][0] >= 40) & (h["n"][1] >= 40); sup["split_half"] = {m: float(np.corrcoef(h[m][0][k], h[m][1][k])[0, 1]) for m in ("c", "b", "p")}; sup["split_half"]["n"] = int(k.sum())
ran = P.dropna(subset=["c_vmax", "forty"]); sl = smf.ols("forty ~ c_vmax", ran).fit().params["c_vmax"]
sup["forty"] = dict(r_tracking_vs_official=float(np.corrcoef(ran.c_vmax, ran.forty)[0, 1]), sec_per_yd_s=float(sl), drill_rmse_sec=float(abs(sl) * dspeed_cv["weight_plus_drills"]["rmse"]), weight_rmse_sec=float(abs(sl) * dspeed_cv["weight_only"]["rmse"]))
# size of the speed and pressure association, per tenth of a second in the 40 at the same weight and draft slot
d = Rh.merge(P[["nfl_id", "forty", "combine_weight", "log_pick"]], on="nfl_id").dropna(subset=["forty"]); d["x10"] = -(d.forty - d.forty.mean()) / 0.1; d["wz"] = (d.combine_weight - 270) / 30
m = smf.glm("pressure ~ x10 + edge + C(down) + np.log(yards_to_go.clip(1, 30)) + wz + log_pick", d, family=sm.families.Binomial()).fit(cov_type="cluster", cov_kwds={"groups": d.nfl_id})
per_season = Rh.groupby(["nfl_id", "season"]).size(); regular = float(per_season[per_season >= 250].median())
def ame(beta):
    lin = m.predict(d.assign(x10=0.0), which="linear"); return float((1 / (1 + np.exp(-(lin + beta))) - 1 / (1 + np.exp(-lin))).mean())
b, se = m.params["x10"], m.bse["x10"]
sup["tenth"] = dict(odds_ratio=float(np.exp(b)), ci=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], pp=100 * ame(b), pp_ci=[100 * ame(b - 1.96 * se), 100 * ame(b + 1.96 * se)], rushes=regular,
                    pressures=ame(b) * regular, pressures_ci=[ame(b - 1.96 * se) * regular, ame(b + 1.96 * se) * regular], base_rate=float(d.pressure.mean()), n_players=int(d.nfl_id.nunique()))
mdr = lambda n, kk=4: float(np.tanh((stats.norm.ppf(0.975) + stats.norm.ppf(0.8)) / np.sqrt(n - kk - 3)))
sup["min_detectable_partial_r"] = {str(n): mdr(n) for n in sorted({res["host"][p_[0]]["carry"]["n"] for p_ in PAIRS})}
print(json.dumps(sup, indent=1, default=float))

# %% [markdown]
# ## 8. Figures

# %%
BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#e6e6e6"
SEQ = LinearSegmentedColormap.from_list("g", ["#d6e6fa", "#8fbdf0", "#257de0", "#0f4fa3", "#08264f"])
mpl.rcParams.update({"figure.dpi": 120, "savefig.dpi": 200, "savefig.bbox": "tight", "figure.facecolor": "white", "axes.facecolor": "white", "font.family": "DejaVu Sans", "font.size": 10.5,
    "axes.titlesize": 12, "axes.titleweight": "bold", "axes.titlelocation": "left", "axes.labelcolor": INK, "text.color": INK, "axes.edgecolor": "#b5b5b5", "axes.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": 9.5, "ytick.labelsize": 9.5, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.7, "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 9.5})
NORM = Normalize(0, 0.7)

def upright(x, y, u):
    """Rotate a path so that direction u points up the page, without mirroring."""
    dx, dy = x - x[0], y - y[0]; return dx * u[1] - dy * u[0], dx * u[0] + dy * u[1]

def trace(ax, X, Y, g, lw=4.5):
    pts = np.column_stack([X, Y]).reshape(-1, 1, 2); seg = np.concatenate([pts[:-1], pts[1:]], axis=1)
    lc = LineCollection(seg, cmap=SEQ, norm=NORM, linewidth=lw, capstyle="round"); lc.set_array(np.nan_to_num(g[:-1])); ax.add_collection(lc)
    ax.plot(X[0], Y[0], "o", ms=6, mfc="white", mec=INK, mew=1.2, zorder=5)

def combine_rep(nid, drill, side=None):
    best = None
    for e, g in ct[(ct.nfl_id == nid) & (ct.drill_name == drill)].groupby("event_id"):
        s, at, an = kinematics(g.x.values, g.y.values); m5 = rolling_mean(an, 5)
        sd = "L" if np.nanmax(m5) > -np.nanmin(m5) else "R"
        if side is None or sd == side: best = (g.x.values, g.y.values, np.abs(m5) / G_YD, s)
    return best

def heading(x, y, s):
    i = int(np.argmax(s > 1.0)); j = min(i + 6, len(x) - 1); u = np.array([x[j] - x[i], y[j] - y[i]]); return u / np.linalg.norm(u)

def sack_play(nid):
    c = rush[(rush.nfl_id == nid) & (rush.sack >= 1) & rush.host_def & (rush.edge == 1)].sort_values("corner", ascending=False).iloc[0]
    t = (pl.scan_csv(f"{D}/game_tracking_{c.season}.csv", null_values=["NA", ""], infer_schema_length=200000)
         .filter((pl.col("game_id") == int(c.game_id)) & (pl.col("play_id") == int(c.play_id)) & (pl.col("nfl_id") == int(nid))).sort("time").collect().to_pandas())
    i0, i1 = rush_window(t); s, at, an = kinematics(t.x.values, t.y.values); m5 = np.abs(rolling_mean(an, 5)) / G_YD
    u = np.array([-1.0, 0.0]) if c.play_direction == "right" else np.array([1.0, 0.0])
    X, Y = upright(t.x.values[i0:i1 + 1], t.y.values[i0:i1 + 1], u)
    return X, Y, m5[i0:i1 + 1], c

def fig1(a_name="Laiatu Latu", b_name="Jared Verse"):
    fig, axes = plt.subplots(2, 3, figsize=(11.5, 8.2), gridspec_kw=dict(width_ratios=[1.3, 1.15, 0.9], hspace=0.38, wspace=0.08, top=0.9, bottom=0.14))
    rank = P.bend.rank(ascending=False); caps = []; n_b = int(P.bend.notna().sum())
    def crop(X, Y, g, after=10):
        k = int(np.nanargmax(g)); e = min(len(X), k + after); return X[:e], Y[:e], g[:e], k
    def lab(ax, X, Y, g, off=(0, 11), ha="center"):
        ax.annotate(f"peak {np.nanmax(g):.2f} g", (X[-1], Y[-1]), xytext=off, textcoords="offset points", ha=ha, va="center", fontsize=10, fontweight="bold")
    for r_, name in enumerate([a_name, b_name]):
        row = P[P.display_name == name].iloc[0]; nid = row.nfl_id
        ax = axes[r_, 0]
        for side in ("L", "R"):
            rep = combine_rep(nid, "PASS_RUSH_DRILL", side)
            if rep is None: continue
            x, y, g, s = rep; X, Y = upright(x, y, heading(x, y, s)); X, Y, g, k = crop(X, Y, g); trace(ax, X, Y, g)
            rising = Y[-1] > Y[max(0, len(Y) - 9)]      # label above the end of an arc that is still climbing, below one that is falling
            lab(ax, X, Y, g, off=(0, 12) if rising else (-4, -14), ha="center" if rising else "left")
        ax.set_title("Combine: pass-rush drill")
        ax = axes[r_, 1]; x, y, g, s = combine_rep(nid, "RUN_THE_HOOP_DRILL"); X, Y = upright(x, y, heading(x, y, s)); trace(ax, X, Y, g)
        ax.set_title("Combine: hoop drill")
        ax = axes[r_, 2]; X, Y, g, c = sack_play(nid); trace(ax, X, Y, g); k = int(np.nanargmax(g))
        lab(ax, X, Y, g, off=(-9, 0), ha="right")
        ax.set_title(f"NFL sack, {int(c.season)} week {int(c.week)}"); caps.append((name, int(c.season), int(c.week), c.play_description, float(np.nanmax(g))))
        for a_ in axes[r_]:
            a_.set_aspect("equal", adjustable="datalim"); a_.autoscale(); a_.margins(0.14); a_.set_xticks([]); a_.set_yticks([]); a_.grid(False)
            for sp in a_.spines.values(): sp.set_visible(False)
        yy = axes[r_, 0].get_position().y1 + 0.045
        fig.text(0.125, yy, f"{name}", fontsize=14, fontweight="bold", va="bottom")
        fig.text(0.125 + 0.0115 * len(name) + 0.012, yy + 0.002, f"pick {int(row.draft_overall_pick)}, {int(row.draft_year)}.  Combine Bend {row.bend_g:.2f} g, rank {int(rank[row.name])} of {n_b} defensive linemen", fontsize=11, color=MUTED, va="bottom")
    cax = fig.add_axes([0.25, 0.085, 0.5, 0.018]); cb = fig.colorbar(mpl.cm.ScalarMappable(norm=NORM, cmap=SEQ), cax=cax, orientation="horizontal")
    cb.set_label("Lateral acceleration held for half a second (g)"); cb.outline.set_visible(False)
    fig.text(0.5, 0.004, "White dot is the start. Every path is rotated so the player starts moving up the page.", ha="center", fontsize=9, color=MUTED)
    fig.savefig(f"{FIG}/fig1_bend_traces.png"); plt.show(); return caps
print(fig1())

# %%
def fig2():
    T = T_host[T_host.snaps >= MIN_SNAPS].dropna(subset=["bend", "corner"]); c = res["host"]["Bend"]["carry"]
    C = sm.add_constant(T[CTRL].astype(float)); rx = sm.WLS(T.bend, C, weights=T.snaps).fit().resid; ry = sm.WLS(T.corner, C, weights=T.snaps).fit().resid / G_YD
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.9), gridspec_kw=dict(wspace=0.3))
    wn = Normalize(235, 345); wc = LinearSegmentedColormap.from_list("w", ["#f9c6a5", "#f47230", "#7a2c05"])
    sz = 18 + 110 * T.snaps / T.snaps.max()
    ed = (T.edge_share >= 0.5).values
    for m_, k_ in (("o", ed), ("s", ~ed)): sc = ax[0].scatter(T.bend[k_], T.corner[k_] / G_YD, c=T.combine_weight[k_], cmap=wc, norm=wn, s=sz[k_], marker=m_, edgecolor="white", linewidth=0.8)
    ax[0].scatter([], [], marker="o", color="#b0540f", s=40, label="Mostly edge"); ax[0].scatter([], [], marker="s", color="#b0540f", s=40, label="Mostly interior"); ax[0].legend(loc="lower right", fontsize=8.5)
    b = np.polyfit(T.bend, T.corner / G_YD, 1, w=np.sqrt(T.snaps)); xx = np.linspace(T.bend.min(), T.bend.max(), 10); ax[0].plot(xx, np.polyval(b, xx), color=INK, lw=1.6)
    ax[0].set_title(f"What you see first: r = {c['raw_r']:.2f}"); ax[0].set_xlabel("Combine Bend (z-score within draft class)"); ax[0].set_ylabel("In-game cornering on pass rushes (g)")
    for m_, k_ in (("o", ed), ("s", ~ed)): ax[1].scatter(rx[k_], ry[k_], c=T.combine_weight[k_], cmap=wc, norm=wn, s=sz[k_], marker=m_, edgecolor="white", linewidth=0.8)
    b = np.polyfit(rx, ry, 1, w=np.sqrt(T.snaps)); xx = np.linspace(rx.min(), rx.max(), 10); ax[1].plot(xx, np.polyval(b, xx), color=INK, lw=1.6)
    ax[1].set_title(f"Weight and alignment removed: r = {c['partial_r']:.2f}"); ax[1].set_xlabel("Combine Bend relative to expected for his weight and alignment"); ax[1].set_ylabel("In-game cornering relative to expected (g)")
    cb = fig.colorbar(sc, ax=list(ax), fraction=0.025, pad=0.015); cb.set_label("Combine weight (lb)"); cb.outline.set_visible(False)
    for nm, dx, dy, ha in [("Laiatu Latu", 6, 10, "right"), ("Jared Verse", 7, -12, "left"), ("Will McDonald", 7, 7, "left")]:
        i = T.index[T.display_name == nm]
        if len(i):
            ax[0].annotate(nm, (T.bend[i[0]], T.corner[i[0]] / G_YD), xytext=(dx, dy), textcoords="offset points", fontsize=9, ha=ha)
            ax[1].annotate(nm, (rx[i[0]], ry[i[0]]), xytext=(dx, dy), textcoords="offset points", fontsize=9, ha=ha)
    fig.savefig(f"{FIG}/fig2_mirage.png"); plt.show()
fig2()

# %%
def fig3():
    names = [p_[0] for p_ in PAIRS]; lab = {"Bend": "Bend\n(hoop and pass-rush drills)", "Burst": "Burst\n(best second of the 40)", "Top speed (40)": "Top speed\n(40-yard dash)", "Drill speed": "Drill speed\n(position drills, no 40 needed)"}
    game = {"Bend": "in-game cornering", "Burst": "in-game burst", "Top speed (40)": "game top speed", "Drill speed": "game top speed"}
    fig, ax = plt.subplots(figsize=(9.2, 4.3)); ys = np.arange(len(names))[::-1]
    for yv, n in zip(ys, names):
        c = res["host"][n]["carry"]
        ax.plot([c["raw_r"], c["partial_r"]], [yv, yv], color="#c9c9c9", lw=1.5, zorder=1)
        ax.plot(c["raw_r"], yv, "o", ms=10, mfc="white", mec=MUTED, mew=1.8, zorder=2)
        ax.plot(c["partial_ci"], [yv, yv], color=BLUE, lw=2.2, zorder=3); ax.plot(c["partial_r"], yv, "o", ms=10, color=BLUE, mec="white", mew=1.5, zorder=4)
        ax.text(1.02, yv, f"{c['partial_r']:.2f}  ({c['partial_ci'][0]:.2f} to {c['partial_ci'][1]:.2f}),  n = {c['n']}", va="center", fontsize=9.5, transform=ax.get_yaxis_transform())
        ax.text(-0.36, yv - 0.33, "against " + game[n], fontsize=8.5, color=MUTED, ha="left", va="center")
    ax.axvline(0, color=INK, lw=0.9); ax.set_yticks(ys); ax.set_yticklabels([lab[n] for n in names], fontsize=10); ax.set_xlim(-0.38, 0.85); ax.set_ylim(-0.6, len(names) - 0.4)
    ax.set_xlabel("Correlation between the Combine measure and the matching game measure"); ax.grid(axis="y", visible=False)
    ax.plot([], [], "o", ms=9, mfc="white", mec=MUTED, mew=1.8, label="Raw correlation"); ax.plot([], [], "o-", ms=9, color=BLUE, label="After weight, alignment and class, with 95% interval")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=2); fig.savefig(f"{FIG}/fig3_carry_over.png"); plt.show()
fig3()

# %%
def fig4():
    rows = [("Bend", res["host"]["Bend"]["pressure"], BLUE), ("Burst", res["host"]["Burst"]["pressure"], BLUE), ("Top speed (40 trace)", res["host"]["Top speed (40)"]["pressure"], BLUE),
            ("Drill speed", res["host"]["Drill speed"]["pressure"], BLUE)] + [(k, v, ORANGE) for k, v in official.items()]
    fig, ax = plt.subplots(figsize=(9.2, 5.0)); ys = np.arange(len(rows))[::-1]
    for yv, (n, v, col) in zip(ys, rows):
        ax.plot(v["ci"], [yv, yv], color=col, lw=2.2); ax.plot(v["odds_ratio"], yv, "o", ms=9.5, color=col, mec="white", mew=1.5)
        ax.text(1.02, yv, f"{v['odds_ratio']:.2f}  ({v['ci'][0]:.2f} to {v['ci'][1]:.2f}),  {v['n_players']} players", va="center", fontsize=9.5, transform=ax.get_yaxis_transform())
    ax.axvline(1, color=INK, lw=0.9); ax.axhline(len(official) - 0.5, color="#c9c9c9", lw=0.8, ls=(0, (4, 3)))
    ax.set_yticks(ys); ax.set_yticklabels([r_[0] for r_ in rows], fontsize=10); ax.set_xscale("log"); ax.set_xticks([0.9, 1, 1.1, 1.2, 1.3, 1.4]); ax.set_xticklabels(["0.9", "1.0", "1.1", "1.2", "1.3", "1.4"]); ax.minorticks_off()
    ax.set_xlim(0.85, 1.45); ax.set_xlabel("Odds of a pressure on a pass-rush snap, per one SD better at the Combine\n(same alignment, down, distance, weight and draft slot)"); ax.grid(axis="y", visible=False)
    ax.plot([], [], "o-", color=BLUE, label="From Combine tracking"); ax.plot([], [], "o-", color=ORANGE, label="Official stopwatch and tape numbers"); ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.12), ncol=2)
    fig.savefig(f"{FIG}/fig4_pressure.png"); plt.show()
fig4()

# %%
def fig5():
    X = P.dropna(subset=["drill_speed"]).copy(); ran = X[X.ran_forty == True]; no = X[X.ran_forty != True].merge(T_host[["nfl_id", "snaps"]], on="nfl_id", how="left")
    mph = 3600 / 1760
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.9), gridspec_kw=dict(wspace=0.22))
    ax[0].scatter(ran.drill_speed * mph, ran.c_vmax * mph, s=42, color=BLUE, edgecolor="white", linewidth=0.8); lim = [17, 23.6]; ax[0].plot(lim, lim, color=INK, lw=1)
    ax[0].set_xlim(lim); ax[0].set_ylim(lim); ax[0].set_xlabel("Drill speed: 40 top speed predicted from weight and position drills (mph)"); ax[0].set_ylabel("Top speed actually reached in the 40 (mph)")
    ax[0].set_title(f"Held-out prediction, {len(ran)} linemen who ran the 40")
    ax[0].text(0.04, 0.96, f"R\u00b2 = {dspeed_cv['weight_plus_drills']['cv_r2']:.2f}\nTypical miss {sup['forty']['drill_rmse_sec']:.2f} s of 40 time\n(weight alone: {sup['forty']['weight_rmse_sec']:.2f} s)", transform=ax[0].transAxes, fontsize=10, va="top")
    T = T_host[T_host.snaps >= MIN_SNAPS].dropna(subset=["drill_speed", "g_p975"])
    a = T[T.ran_forty == True]; b = T[T.ran_forty != True]
    ax[1].scatter(a.drill_speed * mph, a.g_p975 * mph, s=42, color="#c5d9f2", edgecolor="white", linewidth=0.8, label=f"Ran the 40 (n = {len(a)})")
    ax[1].scatter(b.drill_speed * mph, b.g_p975 * mph, s=60, color=ORANGE, edgecolor="white", linewidth=0.8, label=f"Skipped the 40 (n = {len(b)})")
    for nm, dx, dy, ha in [("Will McDonald", 7, -3, "left"), ("Tyleik Williams", 7, -3, "left"), ("Donovan Ezeiruaku", 7, -3, "left")]:
        r_ = b[b.display_name == nm]
        if len(r_): ax[1].annotate(nm, (r_.drill_speed.iloc[0] * mph, r_.g_p975.iloc[0] * mph), xytext=(dx, dy), textcoords="offset points", fontsize=8.5, ha=ha)
    c = res["host"]["Drill speed"]["carry"]
    ax[1].set_title(f"Against NFL game speed: r = {c['raw_r']:.2f}, adjusted {c['partial_r']:.2f}"); ax[1].set_xlabel("Drill speed (mph)"); ax[1].set_ylabel("Game top speed, 97.5th percentile of plays (mph)"); ax[1].legend(loc="upper left")
    fig.savefig(f"{FIG}/fig5_drill_speed.png"); plt.show()
fig5()

# %%
# Table 1: the measures. Table 2: names at the two ends of Combine Bend.
t1 = pd.DataFrame([
    dict(measure="Bend", combine_source="Hoop and pass-rush drills, 4 turns", combine_repeatability=f"alpha {rel['alpha_four_turns'][0]:.2f}", share_weight=f"{sup['r2_combine_on_weight']['bend']:.0%}", game_measure="Peak lateral g per pass rush", game_split_half=f"{sup['split_half']['c']:.2f}", share_weight_alignment=f"{sup['r2_game_on_weight_alignment']['corner']:.0%}"),
    dict(measure="Burst", combine_source="40-yard dash, best 1.0 s", combine_repeatability=f"r {rel['rep_c_burst'][0]:.2f}", share_weight=f"{sup['r2_combine_on_weight']['c_burst']:.0%}", game_measure="Peak forward acceleration per pass rush", game_split_half=f"{sup['split_half']['b']:.2f}", share_weight_alignment=f"{sup['r2_game_on_weight_alignment']['burst']:.0%}"),
    dict(measure="Top speed", combine_source="40-yard dash", combine_repeatability=f"r {rel['rep_c_vmax'][0]:.2f}", share_weight=f"{sup['r2_combine_on_weight']['c_vmax']:.0%}", game_measure="97.5th percentile of play top speeds", game_split_half="see section 9", share_weight_alignment=f"{sup['r2_game_on_weight_alignment']['g_p975']:.0%}")])
print(t1.to_string(index=False))
S = T_host[T_host.snaps >= 150].assign(press_pct=lambda d: 100 * d.press_rate, corner_g=lambda d: d.corner / G_YD).merge(P.assign(bend_rank=P.bend.rank(ascending=False))[["nfl_id", "bend_rank"]], on="nfl_id")
cols = ["display_name", "draft_year", "draft_overall_pick", "combine_weight", "bend_rank", "bend_g", "snaps", "edge_share", "corner_g", "press_pct", "sacks"]
edge = S[S.edge_share >= 0.7].dropna(subset=["bend"])
t2 = pd.concat([edge.sort_values("bend", ascending=False).head(5), edge.sort_values("bend").head(5)])[cols].round(2)
print(t2.to_string(index=False)); t2.to_csv(f"{OUT}/table2_names.csv", index=False)
def table1():
    top, bot = t2.iloc[:5], t2.iloc[5:].sort_values("bend_rank"); n_b = int(P.bend.notna().sum())
    heads = ["Player", "Class", "Pick", "Weight\n(lb)", f"Bend rank\n(of {n_b})", "Combine\nBend (g)", "NFL pass\nrushes", "In-game\ncornering (g)", "Pressure\nrate", "Sacks"]
    xs = [0.01, 0.27, 0.33, 0.41, 0.52, 0.63, 0.72, 0.855, 0.945, 1.0]
    cell = lambda r: [r.display_name, f"{int(r.draft_year)}", f"{int(r.draft_overall_pick)}", f"{int(r.combine_weight)}", f"{int(r.bend_rank)}", f"{r.bend_g:.2f}", f"{int(r.snaps)}", f"{r.corner_g:.2f}", f"{r.press_pct:.1f}%", f"{r.sacks:g}"]
    fig, ax = plt.subplots(figsize=(11.5, 4.9)); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1); y = 0.93
    for x, h in zip(xs, heads): ax.text(x, y, h, ha="left" if x == xs[0] else "right", va="center", fontsize=10, fontweight="bold", color=INK)
    ax.plot([0, 1], [y - 0.065, y - 0.065], color=INK, lw=1)
    y -= 0.12
    for label, block in (("Five highest Bend scores", top), ("Five lowest Bend scores", bot)):
        ax.text(xs[0], y, label, fontsize=9.5, color=MUTED, va="center", style="italic"); y -= 0.068
        for _, r in block.iterrows():
            for x, c in zip(xs, cell(r)): ax.text(x, y, c, ha="left" if x == xs[0] else "right", va="center", fontsize=10.5, color=INK)
            y -= 0.068
        ax.plot([0, 1], [y + 0.03, y + 0.03], color="#d9d9d9", lw=0.8); y -= 0.03
    fig.savefig(f"{FIG}/table1_names.png"); plt.show()
table1()
print("edge rushers with 150+ snaps:", len(edge), "| correlation of Combine Bend with pressure rate among them:", round(np.corrcoef(edge.bend, edge.press_rate)[0, 1], 2))

# %% [markdown]
# ## 9. Robustness
# Splits and variants for the bend result and for the speed and pressure result. These were listed in the design before the primary tests ran,
# except where marked exploratory.

# %%
rob = {}
Rh = rush[rush.host_def]
for nm, R in [("edge snaps only", Rh[Rh.edge == 1]), ("interior snaps only", Rh[Rh.edge == 0]), ("rookie season only", Rh.merge(P[["nfl_id", "draft_year"]]).query("season == draft_year"))]:
    T = player_table(R)
    rob[f"bend carry-over, {nm}"] = {k: v for k, v in carry(T, "bend", "corner", nboot=1000, nperm=2000).items() if k in ("n", "raw_r", "partial_r", "partial_ci", "p")}
    rob[f"bend pressure, {nm}"] = pressure_model(R, "bend"); rob[f"top speed pressure, {nm}"] = pressure_model(R, "c_vmax_z")
for mn in (100, 200):
    T = T_host[T_host.snaps >= mn]; rob[f"bend carry-over, at least {mn} snaps"] = {k: v for k, v in carry(T, "bend", "corner", nboot=1000, nperm=2000).items() if k in ("n", "raw_r", "partial_r", "partial_ci", "p")}
rob["bend pressure, season fixed effects"] = pressure_model(Rh, "bend", extra=" + C(season)"); rob["top speed pressure, season fixed effects"] = pressure_model(Rh, "c_vmax_z", extra=" + C(season)")
rob["bend against sacks"] = pressure_model(Rh.assign(sk=(Rh.sack > 0).astype(int)), "bend", y="sk"); rob["top speed against sacks"] = pressure_model(Rh.assign(sk=(Rh.sack > 0).astype(int)), "c_vmax_z", y="sk")
rob["bend pressure, no draft slot control"] = pressure_model(Rh, "bend", pick=False); rob["top speed pressure, no draft slot control"] = pressure_model(Rh, "c_vmax_z", pick=False)
has = P[P.three_cone.notna()].nfl_id
rob["bend pressure, players with no 3-cone time"] = pressure_model(Rh[~Rh.nfl_id.isin(has)], "bend"); rob["bend pressure, players with a 3-cone time"] = pressure_model(Rh[Rh.nfl_id.isin(has)], "bend")
rob["drill speed carry-over, 40 skippers only (exploratory)"] = {k: v for k, v in carry(T_host[T_host.ran_forty != True], "drill_speed_z", "g_p975", controls=["combine_weight", "edge_share"], nboot=1000, nperm=2000).items() if k in ("n", "raw_r", "partial_r", "partial_ci", "p")}
# left against right (exploratory): does the better turning side at the Combine match the better side in games
a = P.assign(asym_c=P.pr_L - P.pr_R)[["nfl_id", "asym_c"]].dropna().merge(Rh.groupby("nfl_id").agg(L=("corner_L", "mean"), R=("corner_R", "mean"), n=("corner", "size")).reset_index()); a = a[a.n >= MIN_SNAPS]
bs = [np.corrcoef(*a.iloc[RNG.choice(len(a), len(a))].assign(d=lambda t: t.L - t.R)[["asym_c", "d"]].values.T)[0, 1] for _ in range(2000)]
rob["left minus right, Combine against game (exploratory)"] = dict(n=len(a), r=float(np.corrcoef(a.asym_c, a.L - a.R)[0, 1]), ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))])
# game top speed: split-half reliability and the same pair in every position group (exploratory)
hh = pm.assign(h=pm.game_id.rank(method="dense").astype(int) % 2).groupby(["nfl_id", "h"]).smax.agg(q=lambda s: s.quantile(0.975), n="size").unstack(); kk = (hh["n"][0] >= 100) & (hh["n"][1] >= 100)
rob["game top speed split-half"] = dict(r=float(np.corrcoef(hh["q"][0][kk], hh["q"][1][kk])[0, 1]), n=int(kk.sum()))
# partial pooling (exploratory): a random intercept for each player in place of clustered errors. Variational Bayes, so the intervals run narrow.
from statsmodels.genmod.bayes_mixed_glm import BinomialBayesMixedGLM
def pressure_glmm(R, x):
    d = R.merge(P[["nfl_id", x, "combine_weight", "log_pick"]], on="nfl_id").dropna(subset=[x]).copy()
    d["xz"] = (d[x] - P[x].mean()) / P[x].std(); d["wz"] = (d.combine_weight - 270) / 30; d["ly"] = np.log(d.yards_to_go.clip(1, 30))
    d["pressure"] = d.pressure.astype(float); d["edge"] = d.edge.astype(float)
    m = BinomialBayesMixedGLM.from_formula("pressure ~ xz + edge + C(down) + ly + wz + log_pick", {"player": "0 + C(nfl_id)"}, d, vcp_p=1.0).fit_vb()
    i = list(m.model.exog_names).index("xz"); b, se = m.fe_mean[i], m.fe_sd[i]
    return dict(n_players=int(d.nfl_id.nunique()), odds_ratio=float(np.exp(b)), ci=[float(np.exp(b - 1.96 * se)), float(np.exp(b + 1.96 * se))], player_sd_logit=float(np.exp(m.vcp_mean[0])))
rob["bend pressure, random intercept per player"] = pressure_glmm(Rh, "bend")
rob["top speed (40) pressure, random intercept per player"] = pressure_glmm(Rh, "c_vmax_z")
print("random intercept:", rob["bend pressure, random intercept per player"], rob["top speed (40) pressure, random intercept per player"])
allf = []
for e, g in ct[ct.drill_name == "FORTY_YARD_DASH"].groupby("event_id"): allf.append(dict(nfl_id=int(g.nfl_id.iloc[0]), v=np.nanmax(kinematics(g.x.values, g.y.values)[0])))
A = combine[["nfl_id", "combine_position", "combine_weight", "draft_year"]].merge(pd.DataFrame(allf).groupby("nfl_id").v.mean().reset_index()).merge(pm.groupby("nfl_id").smax.agg(q=lambda s: s.quantile(0.975), n="size").reset_index()); A = A[A.n >= 100]
def pr_(S):
    C = sm.add_constant(pd.get_dummies(S[["combine_weight", "draft_year"]], columns=["draft_year"], drop_first=True).astype(float)); return np.corrcoef(sm.OLS(S.v, C).fit().resid, sm.OLS(S.q, C).fit().resid)[0, 1]
for g_, S in A.groupby("combine_position"):
    S = S.reset_index(drop=True); b_ = [pr_(S.iloc[RNG.choice(len(S), len(S))]) for _ in range(1000)]
    rob[f"top speed carry-over, {g_} group (weight and class adjusted, exploratory)"] = dict(n=len(S), raw_r=float(np.corrcoef(S.v, S.q)[0, 1]), partial_r=float(pr_(S)), ci=[float(np.percentile(b_, 2.5)), float(np.percentile(b_, 97.5))])
# Checks added after an outside review of the draft (exploratory). Is the bend null a tight bound or a noisy one?
pick = lambda d: {k: v for k, v in d.items() if k in ("n", "raw_r", "beta", "beta_ci", "partial_r", "partial_ci", "p")}
def raw_ci(S, x, y, n=2000):
    S = S[S.snaps >= MIN_SNAPS].dropna(subset=[x, y]).reset_index(drop=True); b_ = [np.corrcoef(*S.iloc[RNG.choice(len(S), len(S))][[x, y]].values.T)[0, 1] for _ in range(n)]
    return dict(n=len(S), r=float(np.corrcoef(S[x], S[y])[0, 1]), ci=[float(np.percentile(b_, 2.5)), float(np.percentile(b_, 97.5))])
# alignment is partly a consequence of body type, so the same test with weight and class only
rob["bend carry-over, weight and class only (no alignment control)"] = pick(carry(T_host, "bend", "corner", controls=[c for c in CTRL if c != "edge_share"], nboot=1000, nperm=2000))
rob["bend carry-over, linemen with a tracked 40 only"] = pick(carry(T_host.dropna(subset=["c_vmax_z"]), "bend", "corner", nboot=1000, nperm=2000))
rob["bend carry-over, Combine top speed added as a control"] = pick(carry(T_host.dropna(subset=["c_vmax_z"]), "bend", "corner", controls=CTRL + ["c_vmax_z"], nboot=1000, nperm=2000))
R40 = Rh.merge(P[["nfl_id", "c_vmax_z"]].rename(columns={"c_vmax_z": "spd"}), on="nfl_id").dropna(subset=["spd"])
rob["bend pressure, linemen with a tracked 40 only"] = pressure_model(R40, "bend"); rob["bend pressure, Combine top speed held fixed"] = pressure_model(R40, "bend", extra=" + spd")
rob["bend against cornering, edge snaps only, raw correlation"] = raw_ci(player_table(Rh[Rh.edge == 1]), "bend", "corner")
# reliability of each side after weight (and alignment) are removed, and the ceiling that puts on any adjusted correlation
def resid(y, X): return sm.OLS(y, sm.add_constant(X.astype(float))).fit().resid
zt_ = zt.assign(nfl_id=bend.nfl_id).merge(DL[["nfl_id", "combine_weight"]]).dropna(subset=TURNS)
zr = pd.DataFrame({t: resid(zt_[t], zt_[["combine_weight"]]) for t in TURNS}); alpha_adj = float(4 / 3 * (1 - zr.var().sum() / zr.sum(axis=1).var()))
hc = Rh.assign(h=pd.factorize(Rh.game_id)[0] % 2).groupby(["nfl_id", "h"]).agg(c=("corner", "mean"), n=("corner", "size")).unstack(); hc.columns = [f"{a}{b}" for a, b in hc.columns]
hc = hc[(hc.n0 >= 40) & (hc.n1 >= 40)].reset_index().merge(T_host[["nfl_id", "combine_weight", "edge_share"]]).dropna()
r_half = float(np.corrcoef(resid(hc.c0, hc[["combine_weight", "edge_share"]]), resid(hc.c1, hc[["combine_weight", "edge_share"]]))[0, 1]); rel_game_adj = 2 * r_half / (1 + r_half)
cB = res["host"]["Bend"]["carry"]; ceil_ = float(np.sqrt(alpha_adj * rel_game_adj)); orB = res["host"]["Bend"]["pressure"]
rob["reliability after adjustment"] = dict(bend_alpha_after_weight=alpha_adj, n_bend=len(zr), game_cornering_split_half_after_weight_alignment=r_half, game_cornering_full_length=float(rel_game_adj), n_game=len(hc),
    ceiling_for_adjusted_r=ceil_, bend_adjusted_r_corrected=float(cB["partial_r"] / ceil_), bend_adjusted_r_upper_corrected=float(min(1, cB["partial_ci"][1] / ceil_)),
    bend_pressure_or_upper_corrected=float(np.exp(np.log(orB["ci"][1]) / np.sqrt(rel["alpha_four_turns"][0]))))
# does Bend just measure speed? lateral g is speed squared over turn radius
q = P.dropna(subset=["bend", "c_vmax"]); rob["Combine Bend against Combine top speed"] = dict(n=len(q), r=float(np.corrcoef(q.bend, q.c_vmax)[0, 1]), r_after_weight=float(np.corrcoef(resid(q.bend, q[["combine_weight"]]), resid(q.c_vmax, q[["combine_weight"]]))[0, 1]))
q = P.dropna(subset=["bend", "three_cone"]); rob["Combine Bend against the 3-cone time"] = dict(n=len(q), r=float(np.corrcoef(q.bend, q.three_cone)[0, 1]), r_after_weight=float(np.corrcoef(resid(q.bend, q[["combine_weight"]]), resid(q.three_cone, q[["combine_weight"]]))[0, 1]))
rob["official 40 pressure, no draft slot control"] = pressure_model(Rh, "sw", Pt=P.assign(sw=-P.forty), pick=False)
# leave-one-draft-class-out log loss for pressure, with and without each Combine measure (the pressure half of the added-value test)
def pressure_loco(R, x, Pt=None, nboot=None):
    Pt = P if Pt is None else Pt; nboot = nboot or max(60, NBOOT // 10)
    d = R.merge(Pt[["nfl_id", x, "combine_weight", "log_pick", "draft_year"]], on="nfl_id").dropna(subset=[x]).reset_index(drop=True)
    d["xz"] = (d[x] - Pt[x].mean()) / Pt[x].std(); d["wz"] = (d.combine_weight - 270) / 30
    X0 = np.asarray(patsy.dmatrix("edge + C(down) + np.log(yards_to_go.clip(1, 30)) + wz + log_pick", d)); X1 = np.column_stack([X0, d.xz.values]); y = d.pressure.values.astype(float); cls = d.draft_year.values
    def ll(idx):
        out = []
        for X in (X0, X1):
            tot = 0.0
            for yr in (2023, 2024, 2025):
                tr, te = idx[cls[idx] != yr], idx[cls[idx] == yr]
                pr = np.clip(sm.Logit(y[tr], X[tr]).fit(disp=0).predict(X[te]), 1e-6, 1 - 1e-6); tot += -(y[te] * np.log(pr) + (1 - y[te]) * np.log(1 - pr)).sum()
            out.append(tot / len(idx))
        return out[1] - out[0], out[0]
    delta, base = ll(np.arange(len(d))); rows = d.groupby("nfl_id").indices; ids = list(rows); bs = []
    for _ in range(nboot):
        try: bs.append(ll(np.concatenate([rows[i] for i in RNG.choice(ids, len(ids))]))[0])
        except Exception: pass
    return dict(n_players=len(ids), logloss_base=float(base), delta=float(delta), delta_ci=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))], share_of_resamples_better=float(np.mean(np.array(bs) < 0)))
rob["held-out pressure log loss, adding Bend"] = pressure_loco(Rh, "bend")
rob["held-out pressure log loss, adding Combine top speed"] = pressure_loco(Rh, "c_vmax_z")
rob["held-out pressure log loss, adding the official 40"] = pressure_loco(Rh, "sw", Pt=P.assign(sw=-P.forty))
rr = lambda v: round(v, 4) if isinstance(v, float) else [round(x, 4) for x in v] if isinstance(v, list) else v
for k_, v in rob.items(): print(k_, {a_: rr(b_) for a_, b_ in v.items() if a_ != "n_snaps"})
json.dump(dict(results=res, official=official, supporting=sup, reliability={k: [float(v[0]), int(v[1])] for k, v in rel.items()}, drill_speed_cv=dspeed_cv, robustness=rob), open(f"{OUT}/results.json", "w"), indent=1, default=float)

# %% [markdown]
# ## 9. Two extra figures for the repository README
# Neither is in the writeup. The first shows where the raw 0.38 comes from; the second is the banner. Both use only numbers computed above.

# %%
def fig_weight():
    A = P.dropna(subset=["bend", "combine_weight"]); B = Tm.dropna(subset=["corner"])
    r2b, r2c = sup["r2_combine_on_weight"]["bend"], sup["r2_game_on_weight_alignment"]["corner"]
    fig, ax = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw=dict(wspace=0.28))
    ax[0].scatter(A.combine_weight, A.bend, s=34, color=BLUE, alpha=0.75, edgecolor="white", linewidth=0.7)
    b = np.polyfit(A.combine_weight, A.bend, 1); xx = np.linspace(A.combine_weight.min(), A.combine_weight.max(), 10); ax[0].plot(xx, np.polyval(b, xx), color=INK, lw=1.6)
    ax[0].set_title(f"Combine Bend falls with weight: R² = {r2b:.2f}"); ax[0].set_xlabel("Combine weight (lb)"); ax[0].set_ylabel("Combine Bend (z-score within draft class)")
    ax[0].text(0.98, 0.96, f"{len(A)} defensive linemen\nwith a Bend score", transform=ax[0].transAxes, ha="right", va="top", fontsize=9.5, color=MUTED)
    ec = LinearSegmentedColormap.from_list("e", ["#9aa3b2", "#f47230"]); sz = 18 + 110 * B.snaps / B.snaps.max()
    sc = ax[1].scatter(B.combine_weight, B.corner / G_YD, c=B.edge_share, cmap=ec, vmin=0, vmax=1, s=sz, edgecolor="white", linewidth=0.8)
    ax[1].set_title(f"Cornering is weight and alignment: R² = {r2c:.2f}"); ax[1].set_xlabel("Combine weight (lb)"); ax[1].set_ylabel("In-game cornering on pass rushes (g)")
    cb = fig.colorbar(sc, ax=ax[1], fraction=0.045, pad=0.02); cb.set_label("Share of rushes from the edge"); cb.outline.set_visible(False)
    ax[1].text(0.98, 0.96, f"{len(B)} linemen with {MIN_SNAPS}+ NFL rushes,\nsized by rushes", transform=ax[1].transAxes, ha="right", va="top", fontsize=9.5, color=MUTED)
    fig.savefig(f"{FIG}/fig6_weight.png"); plt.show()
fig_weight()

# %%
def banner():
    T = Tm.dropna(subset=["bend", "corner"]); c = res["host"]["Bend"]["carry"]; pr = res["host"]["Bend"]["pressure"]
    C = sm.add_constant(T[CTRL].astype(float)); rx = sm.WLS(T.bend, C, weights=T.snaps).fit().resid; ry = sm.WLS(T.corner, C, weights=T.snaps).fit().resid / G_YD
    wc = LinearSegmentedColormap.from_list("w", ["#f9c6a5", "#f47230", "#7a2c05"]); wn = Normalize(235, 345)
    sz = 14 + 90 * T.snaps / T.snaps.max(); ed = (T.edge_share >= 0.5).values
    fig = plt.figure(figsize=(16, 8), dpi=100)
    fig.text(0.5, 0.94, "NFL BIG DATA BOWL 2027  ·  UNIVERSITY TRACK", ha="center", fontsize=15, color=BLUE, fontweight="bold")
    fig.text(0.5, 0.85, "The Bend Mirage", ha="center", fontsize=50, fontweight="bold", color=INK)
    fig.text(0.5, 0.79, "Combine bend is mostly body weight, and what is left has not shown up as pressure", ha="center", fontsize=17, color=MUTED)
    for k, (X, Y, ttl, col, xl, yl) in enumerate([(T.bend, T.corner / G_YD, f"As measured: r = {c['raw_r']:.2f}", BLUE, "Combine Bend", "NFL cornering (g)"),
                                                   (rx, ry, f"Weight and alignment removed: r = {c['partial_r']:.2f}", ORANGE, "Combine Bend, adjusted", "NFL cornering, adjusted")]):
        ax = fig.add_axes([0.285 + k * 0.245, 0.17, 0.19, 0.5])
        for m_, k_ in (("o", ed), ("s", ~ed)): ax.scatter(X[k_], Y[k_], c=T.combine_weight[k_], cmap=wc, norm=wn, s=sz[k_], marker=m_, edgecolor="white", linewidth=0.8)
        b = np.polyfit(X, Y, 1, w=np.sqrt(T.snaps)); xx = np.linspace(X.min(), X.max(), 10); ax.plot(xx, np.polyval(b, xx), color=INK, lw=2)
        ax.set_title(ttl, fontsize=13, color=col, loc="left"); ax.set_xlabel(xl, fontsize=11); ax.set_ylabel(yl, fontsize=11); ax.tick_params(labelsize=9)
    def stat(x, big, lines, col):
        fig.text(x, 0.47, big, ha="center", fontsize=54, fontweight="bold", color=col)
        fig.text(x, 0.435, "\n".join(lines), ha="center", va="top", fontsize=12.5, color=MUTED, linespacing=1.5)
    stat(0.135, f"{len(T)}", ["defensive linemen with", f"{MIN_SNAPS}+ NFL pass rushes,", "2023 to 2025 draft classes"], INK)
    stat(0.865, f"{pr['odds_ratio']:.2f}", ["pressure odds ratio per SD", "of Combine Bend", f"95% CI {pr['ci'][0]:.2f} to {pr['ci'][1]:.2f}"], BLUE)
    cax = fig.add_axes([0.36, 0.06, 0.16, 0.018]); cb = fig.colorbar(plt.cm.ScalarMappable(norm=wn, cmap=wc), cax=cax, orientation="horizontal"); cb.outline.set_visible(False)
    cb.ax.tick_params(labelsize=10, colors=MUTED); fig.text(0.355, 0.066, "Combine weight (lb)", ha="right", va="center", fontsize=11, color=MUTED)
    lx = fig.add_axes([0.56, 0.045, 0.12, 0.05]); lx.axis("off"); lx.set_xlim(0, 1); lx.set_ylim(0, 1)
    lx.scatter([0.05], [0.5], s=90, marker="o", color="#b0540f"); lx.text(0.12, 0.5, "edge", va="center", fontsize=11, color=MUTED)
    lx.scatter([0.45], [0.5], s=90, marker="s", color="#b0540f"); lx.text(0.52, 0.5, "interior", va="center", fontsize=11, color=MUTED)
    fig.savefig(f"{FIG}/banner.png", dpi=150, bbox_inches=None); plt.show()
banner()
