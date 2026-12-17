import sys; sys.path.insert(0, "src")
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 80)
D="data/nfl-big-data-bowl-2027"
g = pl.read_csv(f"{D}/games.csv")
pp = pl.read_parquet("cache/player_play.parquet").join(g.select("game_id","season","season_type","week"), on="game_id")
rush = pp.filter(pl.col("player_get_off").is_not_null() & (pl.col("season_type")!="PRE") & pl.col("lined_up_position").is_in(["EDGE","INTERIOR_LINE"]))
keys = rush.select("game_id","play_id","nfl_id")
out=[]
for yr in (2023,2024,2025):
    t = pl.scan_parquet(f"cache/game_tracking_{yr}.parquet").join(keys.lazy(), on=["game_id","play_id","nfl_id"], how="inner").sort(["game_id","play_id","nfl_id","time"]).collect().to_pandas()
    print(yr, len(t), t.groupby(["game_id","play_id","nfl_id"]).ngroups)
    for (gid,pid,nid), d in t.groupby(["game_id","play_id","nfl_id"], sort=False):
        ev = d.event.values; sn = np.where(ev=="ball_snap")[0]
        if len(sn)==0: out.append(dict(game_id=gid,play_id=pid,nfl_id=nid,ok=0)); continue
        i0 = sn[0]
        endev = np.where(np.isin(ev, ["pass_forward","qb_sack","qb_strip_sack","run","fumble"]) & (np.arange(len(ev))>i0))[0]
        i1 = endev[0] if len(endev) else len(d)-1
        i1 = min(i1, i0+50)
        x=d.x.values; y=d.y.values
        s, at, an = kinematics(x,y)
        seg = slice(i0, i1+1)
        if i1-i0 < 8: out.append(dict(game_id=gid,play_id=pid,nfl_id=nid,ok=0, nfr=i1-i0)); continue
        m5 = rolling_mean(an,5)[seg]; ss = s[seg]
        if np.all(np.isnan(m5)): out.append(dict(game_id=gid,play_id=pid,nfl_id=nid,ok=0, nfr=i1-i0)); continue
        k = np.nanargmax(np.abs(m5))
        out.append(dict(game_id=gid,play_id=pid,nfl_id=nid,ok=1,nfr=i1-i0, pre=i0, pk5=np.abs(m5[k]), sgn=np.sign(m5[k]), s_pk=ss[k], t_pk=k*0.1,
                        smax=np.nanmax(ss), at_max=np.nanmax(rolling_mean(at,5)[seg]), dist=np.hypot(x[i1]-x[i0], y[i1]-y[i0]),
                        depth=abs(x[i1]-x[i0]), lat=y[i1]-y[i0], y0=y[i0], x0=x[i0], end=ev[i1] if isinstance(ev[i1],str) else "none",
                        pk5_fast=np.nanmax(np.where(ss>3.0, np.abs(m5), np.nan)) if np.any(ss>3.0) else np.nan))
G = pd.DataFrame(out).merge(rush.select("game_id","play_id","nfl_id","lined_up_position","season","week","blitzing","player_get_off","time_to_pressure","quick_pressure","sack","dropback_duration","pass_result","play_direction","down","yards_to_go").to_pandas(), on=["game_id","play_id","nfl_id"])
G.to_parquet("cache/_rush_explore.parquet")
print(G.ok.value_counts().to_dict()); G=G[G.ok==1]
print(G[["nfr","pre","pk5","s_pk","t_pk","smax","at_max","dist","depth","pk5_fast"]].describe().round(2).to_string())
print(G.end.value_counts().to_dict())
print(G.groupby("lined_up_position")[["pk5","pk5_fast","s_pk","t_pk","smax","at_max","depth"]].mean().round(2).to_string())
# split-half reliability odd/even games by player, min 50 rushes each half
def rel(G, col, agg="mean", mn=40):
    G = G.dropna(subset=[col]).copy(); G["half"] = G.groupby("nfl_id").game_id.transform(lambda s: pd.factorize(s)[0] % 2)
    a = G.groupby(["nfl_id","half"])[col].agg([agg,"size"]).unstack()
    a = a[(a["size"][0]>=mn)&(a["size"][1]>=mn)]
    return round(np.corrcoef(a[agg][0], a[agg][1])[0,1],3), len(a)
q90 = lambda s: s.quantile(0.9)
for pos in ["EDGE","INTERIOR_LINE",None]:
    S = G if pos is None else G[G.lined_up_position==pos]
    print(pos, {c:(rel(S,c), rel(S,c,q90)) for c in ["pk5","pk5_fast","smax","at_max","t_pk"]})
