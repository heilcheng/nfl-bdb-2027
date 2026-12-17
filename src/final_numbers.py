"""All numbers quoted in the writeup, under the snap definition fixed first (any snap with a get-off time)
and under the host's definition of a pass-rush opportunity (blitzing is True on a dropback)."""
import sys, os, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, statsmodels.api as sm, statsmodels.formula.api as smf
import analysis as A
from analysis import load, player_table, h1, h2, h3_corner, MIN_SNAPS, RNG
from amend2 import partial_r

P, rush = load()
for f in ["combine_forty", "game_top_speed", "drill_speed"]:
    P = P.merge(pd.read_parquet(f"cache/{f}.parquet"), on="nfl_id", how="left")
host = rush[(rush.blitzing == True) & rush.pass_result.notna()]
out = {"snap_counts": {"get_off_definition": int((rush.season_type == "REG").sum()), "host_definition": int((host.season_type == "REG").sum()),
                       "pressure_rate_host": float(host[host.season_type == "REG"].pressure.mean())}}
TRAITS = [("bend", "bend", "corner"), ("burst", "c_burst_z", "burst"), ("top_speed", "c_vmax_z", "g_p975"), ("drill_speed", "drill_speed_z", "g_p975")]
RAW = {"bend": "bend", "burst": "c_burst", "top_speed": "c_vmax", "drill_speed": "drill_speed"}
for tag, R in [("host", host), ("getoff", rush)]:
    T, r = player_table(P, R); Tm = T[T.snaps >= MIN_SNAPS]
    if tag == "host": T.to_parquet("cache/player_table_host.parquet"); r.to_parquet("cache/rush_host_reg.parquet")
    o = {"n_players_min_snaps": int(len(Tm)), "r2_weight_edge_class": {}}
    for name, x, y in TRAITS:
        o[f"carry_{name}"] = h1(Tm, x=x, y=y, nboot=3000, nperm=5000)
        o[f"partial_{name}"] = partial_r(Tm, RAW[name], y, nboot=3000)
        o[f"pressure_{name}"] = h2(r, P, x=x)
        S = Tm.dropna(subset=[x, y]).assign(bend=lambda d: d[x])
        o[f"loco_{name}"] = h3_corner(S, y=y, base=("combine_weight", "log_pick", "edge_share"), nboot=1000)
    for c, sign in [("forty", -1), ("ten_yd_split", -1), ("three_cone", -1), ("short_shuttle", -1), ("vertical", 1), ("broad_jump", 1), ("bench_reps", 1)]:
        Pc = P.assign(sw=sign * P[c]); o[f"pressure_official_{c}"] = h2(r, Pc, x="sw")
    o["pressure_log_pick_only"] = None
    # reliability of the game measures within this definition
    rr = r.assign(h=pd.factorize(r.game_id)[0] % 2); g = rr.groupby(["nfl_id", "h"]).agg(c=("corner", "mean"), b=("burst", "mean"), n=("corner", "size"), p=("pressure", "mean")).unstack()
    k = (g["n"][0] >= 40) & (g["n"][1] >= 40)
    o["split_half"] = {m: float(np.corrcoef(g[m][0][k], g[m][1][k])[0, 1]) for m in ("c", "b", "p")}; o["split_half"]["n"] = int(k.sum())
    out[tag] = o
# Holm over the six pre-specified tests (bend, burst, top speed: carry-over and pressure), host definition
for tag in ("host", "getoff"):
    p = {f"carry_{n}": out[tag][f"carry_{n}"]["p_perm"] for n in ("bend", "burst", "top_speed")}
    p.update({f"pressure_{n}": out[tag][f"pressure_{n}"]["p"] for n in ("bend", "burst", "top_speed")})
    srt = sorted(p.items(), key=lambda t: t[1]); adj, run = {}, 0
    for i, (k, v) in enumerate(srt): run = max(run, min(1, (len(srt) - i) * v)); adj[k] = run
    out[tag]["holm"] = adj
json.dump(out, open("results/final.json", "w"), indent=1)
rd = lambda v: round(v, 3) if isinstance(v, float) else [round(x, 3) for x in v] if isinstance(v, list) else v
for tag in ("host", "getoff"):
    print("==", tag, out[tag]["n_players_min_snaps"], out[tag]["split_half"])
    for k, v in out[tag].items():
        if isinstance(v, dict) and k not in ("split_half", "r2_weight_edge_class"): print(k, json.dumps({a: rd(b) for a, b in v.items() if a not in ("p_ols", "r2_full", "n_snaps", "events", "base_rate")}))
print(out["snap_counts"])
