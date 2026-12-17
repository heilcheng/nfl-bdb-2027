import sys; sys.path.insert(0, "src")
import pandas as pd, polars as pl, numpy as np
from kin import kinematics, rolling_mean
from scipy.stats import spearmanr, pearsonr
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 80)
D="data/nfl-big-data-bowl-2027"
cr = pl.read_csv(f"{D}/combine_results.csv", null_values=["NA",""]).to_pandas()
ct = pl.read_parquet("cache/combine_tracking.parquet").to_pandas()
ct = ct[(ct.entity_type=="PLAYER")].sort_values(["event_id","time"])
def turn_metrics(d):
    s, at, an = kinematics(d.x.values, d.y.values)
    ok = s > 1.0
    om = np.where(ok, an / s, 0.0)             # heading rate rad/s
    hd = np.nancumsum(np.nan_to_num(om)) * 0.1 * 180/np.pi   # cumulative heading deg
    return s, at, an, hd
rows=[]
for e, d in ct[ct.drill_name=="PASS_RUSH_DRILL"].groupby("event_id"):
    s, at, an, hd = turn_metrics(d)
    tot = hd[-1]; sg = np.sign(tot)
    if abs(tot) < 50: continue
    h = hd*sg; a = an*sg
    i0 = np.argmax(h >= 15); i1 = np.argmax(h >= 75)
    if i1 <= i0: continue
    seg = slice(i0, i1+1)
    rows.append(dict(nfl_id=d.nfl_id.iloc[0], side="L" if sg>0 else "R", tot=abs(tot),
        pk5=np.nanmax(rolling_mean(a,5)), mean_an=np.nanmean(a[seg]), t_turn=(i1-i0)*0.1, s_turn=np.nanmean(s[seg]), s_min=np.nanmin(s[seg]),
        s_in=s[i0], s_out=s[i1], radius=np.nanmean(s[seg]**2/np.abs(a[seg]).clip(0.5)), smax=np.nanmax(s), t_start=i0*0.1))
P = pd.DataFrame(rows)
print(P.describe().round(2).to_string())
w = P.pivot_table(index="nfl_id", columns="side", values=["pk5","mean_an","t_turn","s_turn","s_min","radius","s_out"], aggfunc="mean")
print("PASS RUSH left vs right rep reliability (pearson, n):")
for m in ["pk5","mean_an","t_turn","s_turn","s_min","radius","s_out"]:
    x = w[m].dropna(); print(f"  {m:8s} r={pearsonr(x.L,x.R)[0]:.2f} rho={spearmanr(x.L,x.R)[0]:.2f} n={len(x)}  meanL={x.L.mean():.2f} meanR={x.R.mean():.2f}")
# hoop: split into left-turn and right-turn loops
rows=[]
for e, d in ct[ct.drill_name=="RUN_THE_HOOP_DRILL"].groupby("event_id"):
    s, at, an, hd = turn_metrics(d)
    m5 = rolling_mean(an,5)
    L = an > 2.0; Rr = an < -2.0
    rows.append(dict(nfl_id=d.nfl_id.iloc[0], pkL=np.nanmax(m5), pkR=-np.nanmin(m5), meanL=np.nanmean(an[L]), meanR=-np.nanmean(an[Rr]),
                     sL=np.nanmean(s[L]), sR=np.nanmean(s[Rr]), nL=L.sum(), nR=Rr.sum(), dur=len(d)*0.1,
                     top10=np.nanmean(np.sort(np.abs(an[~np.isnan(an)]))[-20:]), turnL=hd.max()-hd.min()))
H = pd.DataFrame(rows).groupby("nfl_id").mean()
print(H.describe().round(2).to_string())
print("HOOP left vs right loop:", {m: round(pearsonr(H[m+"L"],H[m+"R"])[0],2) for m in ["pk","mean","s"]})
pr = w.copy(); pr.columns=[f"pr_{a}_{b}" for a,b in pr.columns]
for m in ["pk5","mean_an","s_turn","t_turn","s_min"]: pr[f"pr_{m}"]=pr[[f"pr_{m}_L",f"pr_{m}_R"]].mean(axis=1)
H["hoop_pk"]=(H.pkL+H.pkR)/2; H["hoop_mean"]=(H.meanL+H.meanR)/2; H["hoop_s"]=(H.sL+H.sR)/2
A = pr.join(H, how="outer").join(cr.set_index("nfl_id")[["combine_weight","forty","ten_yd_split","three_cone","short_shuttle","combine_height","draft_year"]])
cols=["pr_pk5","pr_mean_an","pr_s_turn","pr_t_turn","hoop_pk","hoop_mean","hoop_s","top10","combine_weight","forty","ten_yd_split","three_cone","short_shuttle"]
print(A[cols].corr(method="pearson").round(2).to_string())
print(A[cols].notna().sum().to_dict())
A.to_parquet("cache/_bend_explore.parquet")
