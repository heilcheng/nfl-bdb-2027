"""Amendment 2: exposure-free game top speed, and drill speed (top speed without the 40)."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl
from sklearn.linear_model import RidgeCV
from sklearn.model_selection import KFold
from kin import kinematics

D = sys.argv[1]
def play_smax():
    g = pl.read_csv(f"{D}/games.csv").select("game_id", "season", "season_type")
    parts = [pl.scan_csv(f"{D}/game_tracking_{yr}.csv", null_values=["NA", ""], infer_schema_length=200000)
             .group_by(["game_id", "play_id", "nfl_id"]).agg(pl.col("s").max().alias("smax"), pl.len().alias("frames")).collect() for yr in (2023, 2024, 2025)]
    return pl.concat(parts).join(g, on="game_id").to_pandas()

pm = play_smax(); pm.to_parquet("cache/game_play_smax.parquet")
reg = pm[(pm.season_type == "REG") & (pm.smax < 13.5)]
q = reg.groupby("nfl_id").smax.agg(g_p975=lambda s: s.quantile(0.975), g_p90=lambda s: s.quantile(0.90), g_plays="size")
h = reg.assign(h=pd.factorize(reg.game_id)[0] % 2).groupby(["nfl_id", "h"]).smax.quantile(0.975).unstack(); h.columns = ["g_p975_h0", "g_p975_h1"]
top5 = reg.sort_values("smax", ascending=False).groupby("nfl_id").head(5).groupby("nfl_id").smax.mean().rename("g_top5")
G = pd.concat([q, h, top5], axis=1).reset_index(); G.loc[G.g_plays < 100, ["g_p975", "g_p90"]] = np.nan
G.to_parquet("cache/game_top_speed.parquet")
k = G[G.g_plays >= 200]; print("p97.5 split-half r", round(np.corrcoef(k.g_p975_h0, k.g_p975_h1)[0, 1], 3), len(k), "corr p975~log plays", round(np.corrcoef(k.g_p975, np.log(k.g_plays))[0, 1], 3), "top5~log plays", round(np.corrcoef(k.g_top5, np.log(k.g_plays))[0, 1], 3))

# drill speed for the DL group
ct = pl.read_csv(f"{D}/combine_tracking.csv", null_values=["NA", ""], infer_schema_length=100000).to_pandas()
cr = pl.read_csv(f"{D}/combine_results.csv", null_values=["NA", ""]).to_pandas()
dl = cr[cr.combine_position == "DL"]
d = ct[(ct.entity_type == "PLAYER") & ct.nfl_id.isin(dl.nfl_id) & (ct.drill_type == "SKILL_DRILLS_DL")].sort_values(["event_id", "time"])
rows = []
for e, g in d.groupby("event_id"):
    s, at, an = kinematics(g.x.values, g.y.values)
    rows.append(dict(nfl_id=int(g.nfl_id.iloc[0]), drill=g.drill_name.iloc[0], vmax=np.nanmax(s)))
W = pd.DataFrame(rows).groupby(["nfl_id", "drill"]).vmax.mean().unstack()
keep = [c for c in W.columns if W[c].notna().mean() > 0.85]; W = W[keep]
print("drills used:", keep, W.notna().mean().round(2).to_dict())
f = pd.read_parquet("cache/combine_forty.parquet").set_index("nfl_id")
X = dl.set_index("nfl_id")[["combine_weight", "draft_year"]].join(W).join(f[["c_vmax"]])
Xd = X[keep].copy(); miss = Xd.isna().any(axis=1); Xd = Xd.fillna(Xd.mean())
for yr in (2024, 2025): X[f"y{yr}"] = (X.draft_year == yr).astype(float)
feats_w = ["combine_weight", "y2024", "y2025"]; A_w = X[feats_w].values; A_d = np.hstack([A_w, Xd.values])
A_w = (A_w - A_w.mean(0)) / A_w.std(0); A_d = (A_d - A_d.mean(0)) / A_d.std(0)
ran = X.c_vmax.notna().values; y = X.c_vmax.values
def oof(Am, seed):
    p = np.full(len(X), np.nan)
    for tr, te in KFold(5, shuffle=True, random_state=seed).split(np.where(ran)[0]):
        idx = np.where(ran)[0]; m = RidgeCV(alphas=np.logspace(-2, 3, 30)).fit(Am[idx[tr]], y[idx[tr]]); p[idx[te]] = m.predict(Am[idx[te]])
    return p
res = {}
for name, Am in [("weight_only", A_w), ("weight_plus_drills", A_d)]:
    ps = np.nanmean([oof(Am, s) for s in range(20)], axis=0)
    r2 = 1 - np.nansum((y[ran] - ps[ran]) ** 2) / np.sum((y[ran] - y[ran].mean()) ** 2)
    res[name] = dict(cv_r2=float(r2), rmse=float(np.sqrt(np.nanmean((y[ran] - ps[ran]) ** 2)))); X["pred_" + name] = ps
    full = RidgeCV(alphas=np.logspace(-2, 3, 30)).fit(Am[ran], y[ran]); X.loc[~ran, "pred_" + name] = full.predict(Am[~ran])
X["drill_speed"] = X.pred_weight_plus_drills; X["ran_forty"] = ran
X["drill_speed_z"] = X.groupby("draft_year").drill_speed.transform(lambda v: (v - v.mean()) / v.std())
res["n_ran"] = int(ran.sum()); res["n_not"] = int((~ran).sum())
X.reset_index()[["nfl_id", "drill_speed", "drill_speed_z", "ran_forty", "pred_weight_only"]].to_parquet("cache/drill_speed.parquet")
json.dump(res, open("results/drill_speed_cv.json", "w"), indent=1); print(res)
