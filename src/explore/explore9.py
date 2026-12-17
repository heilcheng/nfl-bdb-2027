import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean
from scipy.stats import pearsonr
cr = pl.read_csv("data/nfl-big-data-bowl-2027/combine_results.csv", null_values=["NA",""]).to_pandas()
dl = cr[cr.combine_position=="DL"].set_index("nfl_id")
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
ct = ct[(ct.entity_type=="PLAYER")&ct.nfl_id.isin(dl.index)&ct.drill_name.isin(["PASS_RUSH_DRILL","FORTY_YARD_DASH"])].sort_values(["event_id","time"])
rows=[]
for e,d in ct.groupby("event_id"):
    s,at,an = kinematics(d.x.values,d.y.values)
    rows.append(dict(nfl_id=d.nfl_id.iloc[0], drill=d.drill_name.iloc[0], year=d.draft_year.iloc[0], burst=np.nanmax(rolling_mean(at,5)), burst10=np.nanmax(rolling_mean(at,10)), vmax=np.nanmax(s), vmax_raw=d.s.max(), n=len(d),
                     t10=np.nan))
E=pd.DataFrame(rows)
print(E.groupby(["drill","year"])[["burst","burst10","vmax","n"]].agg(["mean","std","size"]).round(2).to_string())
for dr in ["PASS_RUSH_DRILL","FORTY_YARD_DASH"]:
    g=E[E.drill==dr].copy(); g["k"]=g.groupby("nfl_id").cumcount(); w=g.pivot(index="nfl_id",columns="k",values=["burst","burst10","vmax"])
    for m in ["burst","burst10","vmax"]:
        x=w[m][[0,1]].dropna(); print(dr,m,"rep1-rep2 r=%.2f n=%d"%(pearsonr(x[0],x[1])[0],len(x)))
A=E.groupby(["nfl_id","drill"])[["burst","vmax"]].mean().unstack()
A.columns=[f"{a}_{b[:2]}" for a,b in A.columns]; A=A.join(dl[["combine_weight","forty","ten_yd_split"]])
print(A.corr().round(2).to_string()); print(A.notna().sum().to_dict())
