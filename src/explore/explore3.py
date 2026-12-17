import pandas as pd, polars as pl, numpy as np
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 80); pd.set_option("display.max_rows", 300)
D="data/nfl-big-data-bowl-2027"
R = lambda f: pl.read_csv(f"{D}/{f}", null_values=["NA",""], infer_schema_length=100000).to_pandas()
players, cr, g = R("players.csv"), R("combine_results.csv"), R("games.csv")
pp = pl.read_parquet("cache/player_play.parquet").to_pandas().merge(g[["game_id","season","season_type","week"]], on="game_id")
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
print("gauntlet events with ball frames:", ct[ct.drill_name=="GAUNTLET_DRILL"].groupby("event_id").entity_type.apply(lambda s:(s=="BALL").any()).mean())
print(ct[ct.entity_type=="BALL"].groupby("drill_name").event_id.nunique().sort_values(ascending=False).head(25).to_string())
reg = pp[pp.season_type!="PRE"]
def cnt(mask, name):
    c = reg[mask].groupby("nfl_id").size().rename(name); return c
rush = cnt(reg.player_get_off.notna(), "rush"); blk = cnt(reg.dropback_duration.notna(), "passblock"); rt = cnt(reg.route_ran.notna(), "routes"); cov = cnt(reg.coverage_assignment.notna(), "cov")
t = players.merge(cr[["nfl_id","combine_position","combine_weight","forty","three_cone","short_shuttle"]], on="nfl_id").set_index("nfl_id").join([rush,blk,rt,cov]).fillna({"rush":0,"passblock":0,"routes":0,"cov":0})
for col, grp in [("rush","DL"),("passblock","OL"),("routes","WR"),("routes","TE"),("cov","DB")]:
    s = t[t.combine_position==grp]
    print(grp, col, "n", len(s), {k:int((s[col]>=k).sum()) for k in [1,50,100,200,400]}, "by class >=100:", s[s[col]>=100].groupby("draft_year").size().to_dict())
hoop = ct[(ct.drill_name=="RUN_THE_HOOP_DRILL")&(ct.entity_type=="PLAYER")].groupby("nfl_id").event_id.nunique()
dl = t[t.combine_position=="DL"].join(hoop.rename("hoop_ev"))
print("DL hoop & rush>=100:", ((dl.hoop_ev>0)&(dl.rush>=100)).sum(), " >=50:", ((dl.hoop_ev>0)&(dl.rush>=50)).sum(), "pos:", dl[(dl.hoop_ev>0)&(dl.rush>=100)].nfl_position.value_counts().to_dict())
print("DL three_cone avail among those:", dl[(dl.hoop_ev>0)&(dl.rush>=100)][["forty","three_cone","short_shuttle"]].notna().sum().to_dict())
# rush snaps: where do lined_up_position fall
r = reg[reg.player_get_off.notna()]
print(r.lined_up_position.value_counts().to_dict())
print("pressure (time_to_pressure notna) rate on rush snaps:", r.time_to_pressure.notna().mean(), "sack>0:", (r.sack>0).mean(), "quick:", (r.quick_pressure==1).mean())
print(r[["player_get_off","time_to_pressure","time_to_qb_hurry"]].describe().round(2).to_string())
print(reg[reg.lined_up_position.isin(["EDGE","INTERIOR_LINE"])].assign(has=lambda d:d.player_get_off.notna()).groupby(["lined_up_position","has"]).pass_result.apply(lambda s: s.notna().mean()).to_string())
