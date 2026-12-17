"""Secondary and exploratory analyses listed in DESIGN.md, plus robustness checks."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
import statsmodels.api as sm
import analysis as A
from analysis import load, player_table, h1, h2, h3_corner, MIN_SNAPS

P, rush = load(); T, r = player_table(P, rush); Tm = T[T.snaps >= MIN_SNAPS]
out = {}
kw = dict(nboot=2000, nperm=5000)
# splits
for name, al in [("edge_only", "EDGE"), ("interior_only", "INTERIOR_LINE")]:
    Ta, ra = player_table(P, rush, align=al); Ta = Ta[Ta.snaps >= MIN_SNAPS]
    out[f"H1_{name}"] = h1(Ta, controls=("combine_weight", "c2024", "c2025"), **kw)
    out[f"H2_{name}"] = h2(ra, P)
# rookie season only, and with postseason
Tr, rr = player_table(P, rush, rookie_only=True); out["H1_rookie"] = h1(Tr[Tr.snaps >= MIN_SNAPS], **kw); out["H2_rookie"] = h2(rr, P)
Tp, rp = player_table(P, rush, season_types=("REG", "POST")); out["H1_with_post"] = h1(Tp[Tp.snaps >= MIN_SNAPS], **kw); out["H2_with_post"] = h2(rp, P)
# snap thresholds
for mn in (25, 100, 200): out[f"H1_min{mn}"] = h1(T[T.snaps >= mn], **kw)
# more controls for H1: 40 and draft pick
out["H1_plus_forty_pick"] = h1(Tm, controls=("combine_weight", "edge_share", "c2024", "c2025", "forty_f", "forty_miss", "log_pick"), **kw)
# components: pass-rush drill only, hoop only
P2 = P.copy()
for comp, cols in [("pr", ["pr_L_g", "pr_R_g"]), ("hoop", ["hoop_L_g", "hoop_R_g"])]:
    zc = P2[cols].copy()
    for c in cols: zc[c] = P2.groupby("draft_year")[c].transform(lambda v: (v - v.mean()) / v.std())
    P2["bend_" + comp] = zc.mean(axis=1)
T2, r2 = player_table(P2, rush); T2m = T2[T2.snaps >= MIN_SNAPS]
for comp in ("pr", "hoop"): out[f"H1_{comp}_component"] = h1(T2m, x="bend_" + comp, **kw); out[f"H2_{comp}_component"] = h2(r2, P2, x="bend_" + comp)
# stopwatch comparisons for H1: replace bend with each official number (lower time is better, so flip sign)
for c in ["three_cone", "short_shuttle", "forty", "ten_yd_split", "ngs_athleticism_score", "vertical", "broad_jump"]:
    Tc = Tm.dropna(subset=[c]).copy(); Tc["neg"] = -Tc[c] if c not in ("ngs_athleticism_score", "vertical", "broad_jump") else Tc[c]
    out[f"H1_stopwatch_{c}"] = h1(Tc, x="neg", **kw)
    Pc = P.copy(); Pc["neg"] = -Pc[c] if c not in ("ngs_athleticism_score", "vertical", "broad_jump") else Pc[c]
    out[f"H2_stopwatch_{c}"] = h2(r, Pc, x="neg")
# head to head among 3-cone runners, and bend among non-runners
has = Tm[Tm.three_cone.notna()]; no = Tm[Tm.three_cone.isna()]
out["H1_bend_among_3cone_runners"] = h1(has, **kw); out["H1_bend_among_no_3cone"] = h1(no, **kw)
out["H2_bend_among_no_3cone"] = h2(r[r.nfl_id.isin(P[P.three_cone.isna()].nfl_id)], P)
out["H2_bend_among_3cone_runners"] = h2(r[r.nfl_id.isin(P[P.three_cone.notna()].nfl_id)], P)
# chain link 2: in-game cornering against pressure rate (player level, controls weight, edge share, class)
out["link2_corner_to_pressure"] = h1(Tm.assign(bend=Tm.corner), y="press_rate", **kw)
out["H2_quick_pressure"] = h2(r.assign(qp=(r.quick_pressure == 1).astype(int)), P, y="qp")
out["H2_sack"] = h2(r.assign(sk=(r.sack > 0).astype(int)), P, y="sk")
out["H2_season_fe"] = h2(r, P, extra=" + C(season)")
out["H2_min50"] = h2(r[r.nfl_id.isin(Tm.nfl_id)], P)
# other in-game movement outcomes for Bend (does it just proxy general athleticism?)
for y in ("burst", "s_max", "getoff"): out[f"H1_outcome_{y}"] = h1(Tm, y=y, **kw)
# asymmetry (exploratory): Combine left minus right against in-game left minus right
a = P.assign(asym_c=(P.pr_L_g - P.pr_R_g))[["nfl_id", "asym_c"]].dropna()
g = r.groupby("nfl_id").agg(L=("corner_L", "mean"), R=("corner_R", "mean"), n=("corner", "size")).reset_index(); g["asym_g"] = g.L - g.R
m = a.merge(g, on="nfl_id"); m = m[m.n >= MIN_SNAPS]
rs = [np.corrcoef(*m.iloc[A.RNG.choice(len(m), len(m))][["asym_c", "asym_g"]].values.T)[0, 1] for _ in range(4000)]
out["asymmetry"] = dict(n=len(m), r=float(np.corrcoef(m.asym_c, m.asym_g)[0, 1]), ci=[float(np.percentile(rs, 2.5)), float(np.percentile(rs, 97.5))])
out["H3_corner_with_edge_share"] = h3_corner(Tm, base=("combine_weight", "forty_f", "forty_miss", "ten_yd_split_f", "log_pick", "edge_share"), nboot=1000)
json.dump(out, open("results/secondary.json", "w"), indent=1)
for k, v in out.items(): print(k, json.dumps({a: (round(b, 3) if isinstance(b, float) else [round(c, 3) for c in b] if isinstance(b, list) else b) for a, b in v.items()}))
