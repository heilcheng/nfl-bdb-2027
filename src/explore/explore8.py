import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas(); ct["time"]=pd.to_datetime(ct["time"])
def panel(drill, k=6):
    P = ct[(ct.drill_name==drill)]
    evs = pd.Series(P.event_id.unique()).sample(k, random_state=2).values
    fig, ax = plt.subplots(2, k, figsize=(4*k, 7))
    for i, e in enumerate(evs):
        d = P[P.event_id==e].sort_values("time"); p = d[d.entity_type=="PLAYER"]; b = d[d.entity_type=="BALL"]
        s, at, an = kinematics(p.x.values, p.y.values); t = np.arange(len(p))*0.1
        ax[0,i].plot(p.x, p.y, ".-", ms=2); ax[0,i].plot(p.x.iloc[0], p.y.iloc[0], "go"); ax[0,i].set_aspect("equal")
        if len(b): ax[0,i].plot(b.x, b.y, "r.", ms=2)
        ax[0,i].set_title(f"n={len(p)} ball={len(b)} att={p.attempt.iloc[0]}", fontsize=8)
        ax[1,i].plot(t, s, label="speed"); ax[1,i].plot(t, at, label="a_t"); ax[1,i].plot(t, p.s.values, ":", label="s raw"); ax[1,i].axhline(0,color="k",lw=.5); ax[1,i].legend(fontsize=6)
    fig.suptitle(drill); fig.tight_layout(); fig.savefig(f"scratch/{drill}.png", dpi=55); plt.close(fig)
for d in sys.argv[1:]: panel(d)
