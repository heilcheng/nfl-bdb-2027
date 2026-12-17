import pandas as pd, polars as pl, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
ct["time"] = pd.to_datetime(ct["time"])
print(ct.groupby("entity_type")[["x","y","s","a","dis"]].describe().T.round(2).to_string())
# per-event duration, frame gaps
ev = ct[ct.entity_type=="PLAYER"].groupby("event_id").agg(n=("x","size"), t0=("time","min"), t1=("time","max"), drill=("drill_name","first"), nid=("nfl_id","first"))
ev["dur"] = (ev.t1-ev.t0).dt.total_seconds(); ev["gap"] = ev.dur*10+1-ev.n
print(ev.groupby("drill")[["n","dur","gap"]].median().round(1).to_string())
# units check: dis vs sqrt(dx2+dy2) and s*0.1
p = ct[ct.entity_type=="PLAYER"].sort_values(["event_id","time"]).copy()
p["dd"] = np.hypot(p.groupby("event_id").x.diff(), p.groupby("event_id").y.diff())
print("dd/dis ratio median", (p.dd/p.dis).replace([np.inf,-np.inf],np.nan).median(), "s*0.1/dd", (p.s*0.1/p.dd).replace([np.inf,-np.inf],np.nan).median())
def panel(drill, k=6, fn=None, pos=None):
    evs = ev[ev.drill==drill].sample(k, random_state=1).index
    fig, ax = plt.subplots(2, k, figsize=(4*k, 7))
    for i, e in enumerate(evs):
        d = ct[ct.event_id==e].sort_values("time"); pl_ = d[d.entity_type=="PLAYER"]; b = d[d.entity_type=="BALL"]
        t = (pl_.time-pl_.time.iloc[0]).dt.total_seconds()
        ax[0,i].plot(pl_.x, pl_.y, ".-", ms=2); ax[0,i].plot(pl_.x.iloc[0], pl_.y.iloc[0], "go")
        if len(b): ax[0,i].plot(b.x, b.y, "r.", ms=2)
        ax[0,i].set_aspect("equal"); ax[0,i].set_title(f"{e[-16:]} att{pl_.attempt.iloc[0]} n={len(pl_)} ball={len(b)}", fontsize=8)
        ax[1,i].plot(t, pl_.s, label="s"); ax[1,i].plot(t, pl_.a, label="a", alpha=.5)
        if len(b):
            tb = (b.time-pl_.time.iloc[0]).dt.total_seconds(); ax[1,i].plot(tb, b.s, "r.", ms=2, label="ball s")
        ax[1,i].legend(fontsize=6)
    fig.suptitle(drill); fig.tight_layout(); fig.savefig(f"scratch/{fn or drill}.png", dpi=60); plt.close(fig)
for d in ["GAUNTLET_DRILL","RUN_THE_HOOP_DRILL","PASS_RUSH_DROP","FORTY_YARD_DASH","PASS_RUSH_DRILL","THREE_CONE_DRILL","BACK_PEDAL_AND_TRANSITION_45_DEGREE_REACTION","PASS_PRO-MIRROR_DRILL","SHORT_SHUTTLE"]:
    panel(d)
