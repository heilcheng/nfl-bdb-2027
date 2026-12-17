import sys; sys.path.insert(0, "src")
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean
from scipy.stats import pearsonr
pd.set_option("display.width", 250)
cr = pl.read_csv("data/nfl-big-data-bowl-2027/combine_results.csv", null_values=["NA",""]).to_pandas().set_index("nfl_id")
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
ct = ct[(ct.entity_type=="PLAYER")&ct.drill_name.isin(["PASS_RUSH_DRILL","RUN_THE_HOOP_DRILL"])].sort_values(["event_id","time"])
rows=[]
for e, d in ct.groupby("event_id"):
    s, at, an = kinematics(d.x.values, d.y.values)
    for k in (3,5,7):
        pass
    m = {k: rolling_mean(an,k) for k in (3,5,7,9)}
    r = dict(event_id=e, nfl_id=d.nfl_id.iloc[0], drill=d.drill_name.iloc[0], dtype=d.drill_type.iloc[0], year=d.draft_year.iloc[0], attempt=d.attempt.iloc[0])
    for k,v in m.items():
        r[f"L{k}"]=np.nanmax(v); r[f"R{k}"]=-np.nanmin(v)
    rows.append(r)
E = pd.DataFrame(rows)
pr = E[E.drill=="PASS_RUSH_DRILL"].copy()
for k in (3,5,7,9):
    pr[f"pk{k}"]=pr[[f"L{k}",f"R{k}"]].max(axis=1)
pr["side"]=np.where(pr.L5>pr.R5,"L","R")
print(pr.groupby(["year","side"]).pk5.agg(["mean","std","size"]).round(2).to_string())
print(pr.groupby("nfl_id").side.apply(lambda s:"".join(sorted(s))).value_counts().to_dict())
w = pr.pivot_table(index="nfl_id", columns="side", values=["pk3","pk5","pk7","pk9"], aggfunc="mean")
for k in (3,5,7,9):
    x=w[f"pk{k}"].dropna(); print(f"PR pk{k} L-R r={pearsonr(x.L,x.R)[0]:.2f} n={len(x)}")
hp = E[E.drill=="RUN_THE_HOOP_DRILL"]
print(hp.groupby("year")[["L5","R5"]].agg(["mean","std","size"]).round(2).to_string())
for k in (3,5,7,9): print(f"HOOP k{k} L-R r={pearsonr(hp[f'L{k}'],hp[f'R{k}'])[0]:.2f}")
P = pr.groupby("nfl_id").pk5.mean().rename("pr"); H = hp.groupby("nfl_id")[["L5","R5"]].mean().mean(axis=1).rename("hoop")
A = pd.concat([P,H],axis=1).join(cr[["combine_weight","three_cone","forty","draft_year","combine_position"]])
print(A.combine_position.value_counts().to_dict())
x=A.dropna(subset=["pr","hoop"]); print("pr-hoop r", pearsonr(x.pr,x.hoop)[0].round(2), len(x))
# Cronbach alpha over 4 items PR L, PR R, hoop L, hoop R
it = w["pk5"].join(hp.groupby("nfl_id")[["L5","R5"]].mean()).dropna(); z=(it-it.mean())/it.std()
k=4; alpha = k/(k-1)*(1 - z.var().sum()/z.sum(axis=1).var()); print("alpha 4 items", round(alpha,2), len(it)); print(z.corr().round(2).to_string())
