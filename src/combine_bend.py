"""Bend at the Combine: peak sustained lateral acceleration on the four turns
(pass-rush drill left and right arcs, hoop drill left and right loops).
Definition fixed in DESIGN.md before any NFL outcome was examined."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl
from kin import kinematics, rolling_mean, G_YD

def turn_peaks(ct):
    ct = ct[(ct.entity_type == "PLAYER") & ct.drill_name.isin(["PASS_RUSH_DRILL", "RUN_THE_HOOP_DRILL"])]
    ct = ct.sort_values(["event_id", "time"])
    rows = []
    for e, d in ct.groupby("event_id"):
        s, at, an = kinematics(d.x.values, d.y.values)
        m5 = rolling_mean(an, 5)
        L, R = np.nanmax(m5), -np.nanmin(m5)
        base = dict(event_id=e, nfl_id=int(d.nfl_id.iloc[0]), draft_year=int(d.draft_year.iloc[0]))
        if d.drill_name.iloc[0] == "PASS_RUSH_DRILL":
            rows.append(dict(base, turn="pr_L" if L > R else "pr_R", peak=max(L, R)))
        else:
            rows.append(dict(base, turn="hoop_L", peak=L)); rows.append(dict(base, turn="hoop_R", peak=R))
    return pd.DataFrame(rows)

def bend_table(ct, combine_results):
    tp = turn_peaks(ct)
    dl = combine_results.loc[combine_results.combine_position == "DL", ["nfl_id"]]
    tp = tp.merge(dl, on="nfl_id")
    wide = tp.groupby(["nfl_id", "draft_year", "turn"]).peak.mean().unstack("turn").reset_index()
    turns = ["pr_L", "pr_R", "hoop_L", "hoop_R"]
    z = wide[turns].copy()
    for t in turns:
        z[t] = wide.groupby("draft_year")[t].transform(lambda v: (v - v.mean()) / v.std())
    wide["n_turns"] = z.notna().sum(axis=1)
    wide["bend"] = z.mean(axis=1).where(wide.n_turns >= 2)
    wide["bend_g"] = (wide[turns].mean(axis=1) / G_YD).where(wide.n_turns == 4)
    for t in turns: wide[t + "_g"] = wide[t] / G_YD
    return wide.drop(columns=turns)

if __name__ == "__main__":
    D = sys.argv[1]
    ct = pl.read_csv(f"{D}/combine_tracking.csv", null_values=["NA", ""], infer_schema_length=100000).to_pandas()
    cr = pl.read_csv(f"{D}/combine_results.csv", null_values=["NA", ""]).to_pandas()
    b = bend_table(ct, cr); b.to_parquet("cache/bend_players.parquet")
    print(b.describe().round(3).to_string())
