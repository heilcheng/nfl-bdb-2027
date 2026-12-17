import pandas as pd, numpy as np, statsmodels.formula.api as smf
T = pd.read_parquet("cache/player_table.parquet"); T = T[T.snaps>=50]
print(T.groupby("draft_year")[["g_p975","g_top5","g_plays","corner","burst","combine_weight","edge_share","snaps","c_vmax"]].mean().round(2).to_string())
for f in ["g_p975 ~ combine_weight", "g_p975 ~ combine_weight + edge_share", "g_p975 ~ combine_weight + edge_share + C(draft_year)", "g_p975 ~ combine_weight + edge_share + C(draft_year) + np.log(g_plays)", "g_p975 ~ np.log(g_plays)"]:
    m = smf.wls(f, T.dropna(subset=["g_p975"]), weights=T.dropna(subset=["g_p975"]).snaps).fit(); print(f, round(m.rsquared,3))
pm = pd.read_parquet("cache/game_play_smax.parquet"); pm = pm[(pm.season_type=="REG")&pm.nfl_id.isin(T.nfl_id)]
print(pm.groupby("season").smax.describe(percentiles=[.5,.9,.975]).round(2).to_string())
# same players across seasons: p975 by season
q = pm.groupby(["nfl_id","season"]).smax.agg(p=lambda s:s.quantile(.975), n="size").reset_index(); q=q[q.n>=150]
w = q.pivot(index="nfl_id", columns="season", values="p"); print(w.describe().round(2).to_string()); print(w.corr().round(2).to_string()); print((w[2025]-w[2024]).describe().round(2).to_dict())
