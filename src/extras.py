"""Supporting numbers: variance explained by weight, drill speed error in 40-time units, effect size in pressures,
out-of-sample pressure prediction, power, and the top speed pair in the other position groups."""
import sys, os, json, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, pandas as pd, polars as pl, statsmodels.api as sm, statsmodels.formula.api as smf
from scipy import stats
from analysis import load, RNG, MIN_SNAPS

D = sys.argv[1]; out = {}
T = pd.read_parquet("cache/player_table_host.parquet"); Tm = T[T.snaps >= MIN_SNAPS].copy()
r = pd.read_parquet("cache/rush_host_reg.parquet")
P, _ = load()
for f in ["combine_forty", "game_top_speed", "drill_speed"]: P = P.merge(pd.read_parquet(f"cache/{f}.parquet"), on="nfl_id", how="left")
# 1. how much of each measure is weight (Combine) or weight plus alignment (game)
out["r2_combine_on_weight"] = {c: float(smf.ols(f"{c} ~ combine_weight", P.dropna(subset=[c])).fit().rsquared) for c in ["bend", "c_burst", "c_vmax", "drill_speed"]}
out["r2_game_on_weight_alignment"] = {c: float(smf.wls(f"{c} ~ combine_weight + edge_share", Tm.dropna(subset=[c]), weights=Tm.dropna(subset=[c]).snaps).fit().rsquared) for c in ["corner", "burst", "g_p975"]}
out["r2_game_on_weight"] = {c: float(smf.wls(f"{c} ~ combine_weight", Tm.dropna(subset=[c]), weights=Tm.dropna(subset=[c]).snaps).fit().rsquared) for c in ["corner", "burst", "g_p975"]}
# 2. opt-outs
dl = P
out["optout"] = dict(n=int(len(dl)), no_three_cone=float(dl.three_cone.isna().mean()), no_shuttle=float(dl.short_shuttle.isna().mean()), no_forty_time=float(dl.forty.isna().mean()),
                     no_forty_tracking=float(dl.c_vmax.isna().mean()), has_bend=float(dl.bend.notna().mean()), has_drill_speed=float(dl.drill_speed.notna().mean()))
# 3. drill speed error in 40-time units
ran = P.dropna(subset=["c_vmax", "forty"]); m = smf.ols("forty ~ c_vmax", ran).fit()
cv = json.load(open("results/drill_speed_cv.json"))
out["drill_speed"] = dict(cv, sec_per_yds=float(m.params["c_vmax"]), rmse_sec=float(abs(m.params["c_vmax"]) * cv["weight_plus_drills"]["rmse"]), rmse_sec_weight_only=float(abs(m.params["c_vmax"]) * cv["weight_only"]["rmse"]),
                          r_vmax_forty=float(np.corrcoef(ran.c_vmax, ran.forty)[0, 1]))
# 4. effect size in pressures: average marginal effect of +1 SD Combine top speed, weight and pick held fixed
d = r.merge(P[["nfl_id", "c_vmax_z", "combine_weight", "log_pick"]], on="nfl_id").dropna(subset=["c_vmax_z"])
sd = P.c_vmax_z.std(); d["xz"] = (d.c_vmax_z - P.c_vmax_z.mean()) / sd; d["wz"] = (d.combine_weight - 270) / 30
f = "pressure ~ xz + edge + C(down) + np.log(yards_to_go.clip(1, 30)) + wz + log_pick"
fit = smf.glm(f, d, family=sm.families.Binomial()).fit()
p0 = fit.predict(d.assign(xz=0.0)).mean(); p1 = fit.predict(d.assign(xz=1.0)).mean()
snaps_per_season = r.groupby(["nfl_id", "season"]).size(); starters = snaps_per_season[snaps_per_season >= 250].median()
out["speed_effect"] = dict(rate_at_mean=float(p0), rate_plus_1sd=float(p1), diff_pp=float(100 * (p1 - p0)), median_rushes_regulars=float(starters), extra_pressures_per_season=float((p1 - p0) * starters),
                           sd_vmax_yds=float(P.c_vmax.groupby(P.draft_year).std().mean()))
# 5. out-of-sample pressure prediction, leave one draft class out, with and without Combine top speed
d["cls"] = d.nfl_id.map(P.set_index("nfl_id").draft_year); base = "pressure ~ edge + C(down) + np.log(yards_to_go.clip(1, 30)) + wz + log_pick"
def ll(dd):
    res = {}
    for nm, ff in [("base", base), ("speed", base + " + xz")]:
        tot = 0.0
        for yr in (2023, 2024, 2025):
            tr, te = dd[dd.cls != yr], dd[dd.cls == yr]; p = smf.glm(ff, tr, family=sm.families.Binomial()).fit().predict(te).clip(1e-6, 1 - 1e-6)
            tot += -(te.pressure * np.log(p) + (1 - te.pressure) * np.log(1 - p)).sum()
        res[nm] = tot / len(dd)
    return res
l0 = ll(d); ids = d.nfl_id.unique(); grp = {k: v for k, v in d.groupby("nfl_id")}; dl_ = []
for _ in range(300):
    S = pd.concat([grp[i] for i in RNG.choice(ids, len(ids))], ignore_index=True); l = ll(S); dl_.append(l["speed"] - l["base"])
out["pressure_loco_speed"] = dict(logloss_base=l0["base"], logloss_speed=l0["speed"], delta=l0["speed"] - l0["base"], delta_ci=[float(np.percentile(dl_, 2.5)), float(np.percentile(dl_, 97.5))], share_boot_better=float(np.mean(np.array(dl_) < 0)))
# 6. power: smallest partial correlation detectable with 80% power at n players, 4 covariates
def mdr(n, k=4, alpha=0.05, power=0.8):
    z = stats.norm.ppf(1 - alpha / 2) + stats.norm.ppf(power); return float(np.tanh(z / np.sqrt(n - k - 3)))
out["min_detectable_partial_r"] = {str(n): mdr(n) for n in (58, 75)}
# 7. top speed pair in every position group (raw and adjusted for weight and class)
G = pd.read_parquet("cache/game_top_speed.parquet"); cf = pd.read_parquet("cache/combine_forty.parquet")
cr = pl.read_csv(f"{D}/combine_results.csv", null_values=["NA", ""]).to_pandas()
A = cr[["nfl_id", "combine_position", "combine_weight", "draft_year"]].merge(cf, on="nfl_id").merge(G, on="nfl_id").dropna(subset=["g_p975", "c_vmax"])
def pr(S):
    C = sm.add_constant(pd.get_dummies(S[["combine_weight", "draft_year"]], columns=["draft_year"], drop_first=True).astype(float))
    return np.corrcoef(sm.OLS(S.c_vmax, C).fit().resid, sm.OLS(S.g_p975, C).fit().resid)[0, 1]
grp_out = {}
for g, S in A.groupby("combine_position"):
    S = S.reset_index(drop=True); b = [pr(S.iloc[RNG.choice(len(S), len(S))]) for _ in range(2000)]
    grp_out[g] = dict(n=len(S), raw_r=float(np.corrcoef(S.c_vmax, S.g_p975)[0, 1]), partial_r=float(pr(S)), ci=[float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))])
out["top_speed_by_group"] = grp_out
json.dump(out, open("results/extras.json", "w"), indent=1)
rd = lambda v: round(v, 3) if isinstance(v, float) else [round(x, 3) for x in v] if isinstance(v, list) else {a: rd(b) for a, b in v.items()} if isinstance(v, dict) else v
print(json.dumps(rd(out), indent=0))
