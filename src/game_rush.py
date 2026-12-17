"""In-game cornering on NFL pass-rush snaps. Definition fixed in DESIGN.md."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl
from kin import kinematics, rolling_mean

END = ["pass_forward", "qb_sack", "qb_strip_sack", "run", "fumble"]
CTX = ["game_id", "play_id", "nfl_id", "team_abbr", "lined_up_position", "season", "season_type", "week", "blitzing", "player_get_off",
       "time_to_pressure", "time_to_qb_hurry", "quick_pressure", "unblocked_pressure", "sack", "dropback_duration", "pass_result",
       "play_direction", "down", "yards_to_go", "quarter", "offense_formation", "team_coverage_man_zone", "possession_team"]

def rush_snaps(D):
    g = pl.read_csv(f"{D}/games.csv")
    pp = pl.read_csv(f"{D}/player_play.csv", null_values=["NA", ""], infer_schema_length=200000)
    pp = pp.join(g.select("game_id", "season", "season_type", "week"), on="game_id")
    return pp.filter(pl.col("player_get_off").is_not_null() & (pl.col("season_type") != "PRE")
                     & pl.col("lined_up_position").is_in(["EDGE", "INTERIOR_LINE"])).select(CTX)

def per_play(d):
    ev = d.event.values
    sn = np.where(ev == "ball_snap")[0]
    if len(sn) == 0: return None
    i0 = sn[0]
    e = np.where(np.isin(ev, END) & (np.arange(len(ev)) > i0))[0]
    i1 = min(e[0] if len(e) else len(d) - 1, i0 + 50)
    if i1 - i0 < 8: return None
    x, y = d.x.values, d.y.values
    s, at, an = kinematics(x, y)
    seg = slice(i0, i1 + 1)
    m5 = rolling_mean(an, 5)[seg]
    if np.all(np.isnan(m5)): return None
    k = int(np.nanargmax(np.abs(m5)))
    return dict(corner=float(abs(m5[k])), corner_sign=float(np.sign(m5[k])), corner_L=float(np.nanmax(m5)), corner_R=float(-np.nanmin(m5)),
                s_at_peak=float(s[seg][k]), t_peak=k * 0.1, s_max=float(np.nanmax(s[seg])),
                burst=float(np.nanmax(rolling_mean(at, 5)[seg])), frames=int(i1 - i0), y_snap=float(y[i0]), x_snap=float(x[i0]),
                dx=float(x[i1] - x[i0]), dy=float(y[i1] - y[i0]))

if __name__ == "__main__":
    D = sys.argv[1]
    rs = rush_snaps(D); keys = rs.select("game_id", "play_id", "nfl_id")
    out = []
    for yr in (2023, 2024, 2025):
        t = (pl.scan_csv(f"{D}/game_tracking_{yr}.csv", null_values=["NA", ""], infer_schema_length=200000)
             .join(keys.lazy(), on=["game_id", "play_id", "nfl_id"], how="inner")
             .select("game_id", "play_id", "nfl_id", "time", "x", "y", "event")
             .sort(["game_id", "play_id", "nfl_id", "time"]).collect().to_pandas())
        for (gid, pid, nid), d in t.groupby(["game_id", "play_id", "nfl_id"], sort=False):
            r = per_play(d)
            if r is not None: out.append(dict(game_id=gid, play_id=pid, nfl_id=nid, **r))
    R = pd.DataFrame(out).merge(rs.to_pandas(), on=["game_id", "play_id", "nfl_id"])
    R["pressure"] = R.time_to_pressure.notna().astype(int)
    R.to_parquet("cache/rush_plays.parquet")
    print(len(rs), len(R), R.season_type.value_counts().to_dict(), R.pressure.mean())
