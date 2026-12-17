import sys; sys.path.insert(0, "src")
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean, G_YD
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 80)
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
ct = ct[(ct.entity_type=="PLAYER")].sort_values(["event_id","time"])
rows=[]
for (e), d in ct[ct.drill_name.isin(["PASS_RUSH_DRILL","RUN_THE_HOOP_DRILL","THREE_CONE_DRILL"])].groupby("event_id"):
    s, at, an = kinematics(d.x.values, d.y.values)
    for k in (3,5,7,10):
        pass
    m5 = rolling_mean(an, 5); m10 = rolling_mean(an, 10)
    r = dict(event_id=e, nfl_id=d.nfl_id.iloc[0], drill=d.drill_name.iloc[0], attempt=d.attempt.iloc[0], year=d.draft_year.iloc[0], n=len(d),
             pk5L=np.nanmax(m5), pk5R=-np.nanmin(m5), pk10L=np.nanmax(m10), pk10R=-np.nanmin(m10),
             smax=np.nanmax(s), raw_s_corr=np.corrcoef(s[3:-3], d.s.values[3:-3])[0,1],
             net_turn=np.nansum(an/np.where(s>1,s,np.nan))*0.1*180/np.pi,
             dx=d.x.iloc[-1]-d.x.iloc[0], dy=d.y.iloc[-1]-d.y.iloc[0], x0=d.x.iloc[0], y0=d.y.iloc[0])
    i = np.nanargmax(np.abs(m5)); r["s_at_pk"]=s[i]; r["t_pk"]=i*0.1
    rows.append(r)
E = pd.DataFrame(rows); E.to_parquet("cache/_ev_explore.parquet")
for dr, d in E.groupby("drill"):
    print(dr, len(d)); print(d[["n","pk5L","pk5R","pk10L","pk10R","smax","raw_s_corr","net_turn","s_at_pk","t_pk","dx","dy"]].describe().round(2).to_string())
pr = E[E.drill=="PASS_RUSH_DRILL"]
print(pr.groupby("nfl_id").size().value_counts().to_dict(), pr.attempt.value_counts().to_dict())
print(pr.assign(side=np.sign(pr.net_turn)).groupby(["year","side"]).size().to_string())
print(pr.groupby("nfl_id").net_turn.apply(lambda s: tuple(np.sign(s).astype(int))).value_counts().to_dict())
