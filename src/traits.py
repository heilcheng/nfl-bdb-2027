"""Matched traits added in Amendment 1: top speed and burst, Combine and game."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl
from kin import kinematics, rolling_mean

def combine_forty(ct, cr):
    d = ct[(ct.entity_type == "PLAYER") & (ct.drill_name == "FORTY_YARD_DASH")].sort_values(["event_id", "time"])
    rows = []
    for e, g in d.groupby("event_id"):
        s, at, an = kinematics(g.x.values, g.y.values)
        rows.append(dict(nfl_id=int(g.nfl_id.iloc[0]), draft_year=int(g.draft_year.iloc[0]), c_vmax=np.nanmax(s), c_burst=np.nanmax(rolling_mean(at, 10))))
    t = pd.DataFrame(rows).groupby(["nfl_id", "draft_year"]).mean().reset_index().merge(cr[["nfl_id", "combine_position"]], on="nfl_id")
    for c in ["c_vmax", "c_burst"]:
        t[c + "_z"] = t.groupby(["draft_year", "combine_position"])[c].transform(lambda v: (v - v.mean()) / v.std())
    return t.drop(columns=["draft_year", "combine_position"])

def game_top_speed(D):
    g = pl.read_csv(f"{D}/games.csv").filter(pl.col("season_type") == "REG").select("game_id")
    parts = []
    for yr in (2023, 2024, 2025):
        parts.append(pl.scan_csv(f"{D}/game_tracking_{yr}.csv", null_values=["NA", ""], infer_schema_length=200000)
                     .join(g.lazy(), on="game_id").group_by(["game_id", "play_id", "nfl_id"]).agg(pl.col("s").max().alias("smax")).collect())
    pm = pl.concat(parts).to_pandas()
    pm = pm[pm.smax < 13.5]  # drop tracking glitches above any plausible speed
    top5 = pm.sort_values("smax", ascending=False).groupby("nfl_id").head(5).groupby("nfl_id").smax.mean().rename("g_top5")
    n = pm.groupby("nfl_id").size().rename("g_plays")
    half = pm.assign(h=pd.factorize(pm.game_id)[0] % 2).sort_values("smax", ascending=False).groupby(["nfl_id", "h"]).head(5).groupby(["nfl_id", "h"]).smax.mean().unstack()
    half.columns = ["g_top5_h0", "g_top5_h1"]
    return pd.concat([top5, n, half], axis=1).reset_index()

if __name__ == "__main__":
    D = sys.argv[1]
    ct = pl.read_csv(f"{D}/combine_tracking.csv", null_values=["NA", ""], infer_schema_length=100000).to_pandas()
    cr = pl.read_csv(f"{D}/combine_results.csv", null_values=["NA", ""]).to_pandas()
    c = combine_forty(ct, cr); c.to_parquet("cache/combine_forty.parquet")
    g = game_top_speed(D); g.to_parquet("cache/game_top_speed.parquet")
    print(c.describe().round(2).to_string()); print(g.describe().round(2).to_string())
    k = g[g.g_plays >= 200]; print("top5 split-half r", np.corrcoef(k.g_top5_h0, k.g_top5_h1)[0, 1].round(3), len(k))
