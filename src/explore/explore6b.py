import pandas as pd, numpy as np
G = pd.read_parquet("cache/_rush_explore.parquet"); G=G[G.ok==1]
def rel(G, col, fn, mn=40):
    G = G.dropna(subset=[col]).copy(); G["half"] = G.groupby("nfl_id").game_id.transform(lambda s: pd.factorize(s)[0] % 2)
    v = G.groupby(["nfl_id","half"])[col].apply(fn).unstack(); n = G.groupby(["nfl_id","half"]).size().unstack()
    k = (n[0]>=mn)&(n[1]>=mn)
    return round(np.corrcoef(v[0][k], v[1][k])[0,1],2), int(k.sum())
fns = {"mean":np.mean, "q90":lambda s: s.quantile(0.9)}
for pos in ["EDGE","INTERIOR_LINE","ALL"]:
    S = G if pos=="ALL" else G[G.lined_up_position==pos]
    for c in ["pk5","pk5_fast","smax","at_max"]:
        print(pos, c, {k:rel(S,c,f) for k,f in fns.items()})
# season to season stability for EDGE pk5 q90
S = G[G.lined_up_position=="EDGE"]
v = S.groupby(["nfl_id","season"]).pk5.agg(["mean", lambda s:s.quantile(.9), "size"]); v.columns=["mean","q90","n"]
for a,b in [(2023,2024),(2024,2025)]:
    x = v.xs(a,level=1).join(v.xs(b,level=1), lsuffix="a", rsuffix="b", how="inner"); x=x[(x.na>=60)&(x.nb>=60)]
    print(a,b,len(x), round(np.corrcoef(x.meana,x.meanb)[0,1],2), round(np.corrcoef(x.q90a,x.q90b)[0,1],2))
print(G.groupby("nfl_id").lined_up_position.apply(lambda s:(s=="EDGE").mean()).describe().round(2).to_dict())
