"""Amendment 1 tests: burst (T2) and top speed (T3) for the defensive line group."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd
from analysis import load, player_table, h1, h2, h3_corner, MIN_SNAPS

P, rush = load()
P = P.merge(pd.read_parquet("cache/combine_forty.parquet"), on="nfl_id", how="left").merge(pd.read_parquet("cache/game_top_speed.parquet"), on="nfl_id", how="left")
T, r = player_table(P, rush); Tm = T[T.snaps >= MIN_SNAPS]
out = {}
out["T2_burst"] = h1(Tm, x="c_burst_z", y="burst")
out["T3_top_speed"] = h1(Tm, x="c_vmax_z", y="g_top5")
out["T2_pressure"] = h2(r, P, x="c_burst_z"); out["T3_pressure"] = h2(r, P, x="c_vmax_z")
base_no40 = ("combine_weight", "log_pick")
out["T2_loco"] = h3_corner(Tm.dropna(subset=["c_burst_z"]).assign(bend=lambda d: d.c_burst_z), y="burst", nboot=1000)
out["T3_loco"] = h3_corner(Tm.dropna(subset=["c_vmax_z"]).assign(bend=lambda d: d.c_vmax_z), y="g_top5", nboot=1000)
out["T3_loco_no_stopwatch_in_base"] = h3_corner(Tm.dropna(subset=["c_vmax_z"]).assign(bend=lambda d: d.c_vmax_z), y="g_top5", base=base_no40, nboot=1000)
out["T2_loco_no_stopwatch_in_base"] = h3_corner(Tm.dropna(subset=["c_burst_z"]).assign(bend=lambda d: d.c_burst_z), y="burst", base=base_no40, nboot=1000)
# stopwatch versions of the same carry-over tests
Tf = Tm.dropna(subset=["forty"]).assign(neg40=lambda d: -d.forty, neg10=lambda d: -d.ten_yd_split)
out["stopwatch_forty_to_top_speed"] = h1(Tf, x="neg40", y="g_top5", nboot=2000, nperm=5000)
out["stopwatch_ten_to_burst"] = h1(Tf, x="neg10", y="burst", nboot=2000, nperm=5000)
# cross pairs, exploratory
out["x_vmax_to_burst"] = h1(Tm, x="c_vmax_z", y="burst", nboot=2000, nperm=5000)
out["x_burst_to_top_speed"] = h1(Tm, x="c_burst_z", y="g_top5", nboot=2000, nperm=5000)
out["x_vmax_to_corner"] = h1(Tm, x="c_vmax_z", y="corner", nboot=2000, nperm=5000)
p = {"H1": json.load(open("results/primary.json"))["H1"]["p_perm"], "T2": out["T2_burst"]["p_perm"], "T3": out["T3_top_speed"]["p_perm"],
     "H2": json.load(open("results/primary.json"))["H2"]["p"], "T2p": out["T2_pressure"]["p"], "T3p": out["T3_pressure"]["p"]}
o = sorted(p.items(), key=lambda t: t[1]); adj = {}; run = 0
for i, (k, v) in enumerate(o): run = max(run, min(1, (len(o) - i) * v)); adj[k] = run
out["holm_all_six"] = adj; out["raw_p"] = p
json.dump(out, open("results/amend1.json", "w"), indent=1)
rd = lambda v: round(v, 4) if isinstance(v, float) else [round(x, 4) for x in v] if isinstance(v, list) else v
for k, v in out.items(): print(k, json.dumps({a: rd(b) for a, b in v.items()}))
