"""Amendment 2 tests: exposure-free game top speed, drill speed (T4), and physical-unit summaries."""
import sys, os, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, statsmodels.api as sm
from analysis import load, player_table, h1, h2, h3_corner, MIN_SNAPS, RNG

def tables():
    P, rush = load()
    for f in ["combine_forty", "game_top_speed", "drill_speed"]:
        P = P.merge(pd.read_parquet(f"cache/{f}.parquet"), on="nfl_id", how="left")
    T, r = player_table(P, rush)
    return P, rush, T, r

def partial_r(T, x, y, controls=("combine_weight", "edge_share", "c2024", "c2025"), nboot=4000):
    T = T.dropna(subset=[x, y]).copy(); T["c2024"] = (T.draft_year == 2024) * 1.0; T["c2025"] = (T.draft_year == 2025) * 1.0
    def pr(S):
        C = sm.add_constant(S[list(controls)].astype(float)); w = S.snaps
        rx = sm.WLS(S[x], C, weights=w).fit().resid; ry = sm.WLS(S[y], C, weights=w).fit().resid
        m = sm.WLS(ry, sm.add_constant(rx), weights=w).fit()
        cw = np.cov(rx, ry, aweights=w); return cw[0, 1] / np.sqrt(cw[0, 0] * cw[1, 1]), m.params.iloc[1]
    r0, s0 = pr(T); b = np.array([pr(T.iloc[RNG.choice(len(T), len(T))]) for _ in range(nboot)])
    return dict(n=len(T), partial_r=float(r0), partial_r_ci=[float(np.percentile(b[:, 0], 2.5)), float(np.percentile(b[:, 0], 97.5))],
                slope=float(s0), slope_ci=[float(np.percentile(b[:, 1], 2.5)), float(np.percentile(b[:, 1], 97.5))], raw_r=float(np.corrcoef(T[x], T[y])[0, 1]))

if __name__ == "__main__":
    P, rush, T, r = tables(); Tm = T[T.snaps >= MIN_SNAPS]; T.to_parquet("cache/player_table.parquet")
    out = {}
    out["T3_p975"] = h1(Tm, x="c_vmax_z", y="g_p975"); out["T3_top5_as_first_fixed"] = h1(Tm, x="c_vmax_z", y="g_top5", nboot=2000, nperm=5000)
    out["T3_p975_plus_logplays"] = h1(Tm.assign(lp=np.log(Tm.g_plays)), x="c_vmax_z", y="g_p975", controls=("combine_weight", "edge_share", "c2024", "c2025", "lp"), nboot=2000, nperm=5000)
    out["T4_drill_speed"] = h1(Tm, x="drill_speed_z", y="g_p975")
    out["T4_drill_speed_pressure"] = h2(r, P, x="drill_speed_z")
    out["T4_not_ran_forty_only"] = h1(Tm[Tm.ran_forty == False], x="drill_speed_z", y="g_p975", controls=("combine_weight", "edge_share"), nboot=2000, nperm=5000)
    out["stopwatch_forty_p975"] = h1(Tm.dropna(subset=["forty"]).assign(neg40=lambda d: -d.forty), x="neg40", y="g_p975", nboot=2000, nperm=5000)
    for nm, x in [("T3", "c_vmax_z"), ("T4", "drill_speed_z")]:
        S = Tm.dropna(subset=[x, "g_p975"]).assign(bend=lambda d: d[x])
        out[f"{nm}_loco_weight_pick_base"] = h3_corner(S, y="g_p975", base=("combine_weight", "log_pick", "edge_share"), nboot=1000)
    S = Tm.dropna(subset=["c_burst_z", "burst"]).assign(bend=lambda d: d.c_burst_z)
    out["T2_loco_weight_pick_base"] = h3_corner(S, y="burst", base=("combine_weight", "log_pick", "edge_share"), nboot=1000)
    S = Tm.dropna(subset=["c_vmax_z", "g_p975", "forty"]).assign(bend=lambda d: d.c_vmax_z)
    out["T3_loco_official40_in_base"] = h3_corner(S, y="g_p975", base=("combine_weight", "log_pick", "edge_share", "forty"), nboot=1000)
    # partial correlations and physical-unit slopes for the figure
    for nm, x, y in [("bend", "bend", "corner"), ("burst", "c_burst", "burst"), ("top_speed", "c_vmax", "g_p975"), ("drill_speed", "drill_speed", "g_p975")]:
        out[f"partial_{nm}"] = partial_r(Tm, x, y)
    # pressure robustness for top speed
    for nm, sub in [("edge", r[r.lined_up_position == "EDGE"]), ("interior", r[r.lined_up_position == "INTERIOR_LINE"]), ("rookie", r[r.season == r.draft_year])]:
        out[f"T3_pressure_{nm}"] = h2(sub, P, x="c_vmax_z")
    out["T3_pressure_season_fe"] = h2(r, P, x="c_vmax_z", extra=" + C(season)")
    out["T3_pressure_sack"] = h2(r.assign(sk=(r.sack > 0).astype(int)), P, x="c_vmax_z", y="sk")
    out["T3_pressure_quick"] = h2(r.assign(qp=(r.quick_pressure == 1).astype(int)), P, x="c_vmax_z", y="qp")
    json.dump(out, open("results/amend2.json", "w"), indent=1)
    rd = lambda v: round(v, 3) if isinstance(v, float) else [round(x, 3) for x in v] if isinstance(v, list) else v
    for k, v in out.items(): print(k, json.dumps({a: rd(b) for a, b in v.items() if a not in ("p_ols", "r2_full", "n_snaps", "events", "base_rate")}))
