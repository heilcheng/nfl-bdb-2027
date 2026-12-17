import pandas as pd, numpy as np, statsmodels.formula.api as smf
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
T = pd.read_parquet("cache/player_table_host.parquet")
T["press_pct"] = 100*T.press_rate
for c, f in [("bend_oe","bend ~ combine_weight"), ("vmax_oe","c_vmax ~ combine_weight"), ("drill_oe","drill_speed ~ combine_weight")]:
    m = smf.ols(f, T.dropna(subset=[f.split(" ~")[0]])).fit(); T[c] = T[f.split(" ~")[0]] - m.predict(T)
cols = ["display_name","draft_year","nfl_position","draft_overall_pick","combine_weight","forty","three_cone","bend","bend_g","c_vmax","drill_speed","ran_forty","drill_oe","snaps","edge_share","corner","g_p975","press_pct","sacks"]
S = T[T.snaps>=150]
print("TOP BEND, snaps>=150"); print(S.sort_values("bend",ascending=False)[cols].head(12).round(2).to_string())
print("BOTTOM BEND"); print(S.sort_values("bend")[cols].head(8).round(2).to_string())
print("NO FORTY"); print(T[(T.ran_forty==False)&(T.snaps>=50)].sort_values("drill_oe",ascending=False)[cols].round(2).to_string())
print("TOP drill speed over expected, snaps>=150"); print(S.sort_values("drill_oe",ascending=False)[cols].head(10).round(2).to_string())
print(S[["bend","bend_oe","vmax_oe","drill_oe","press_rate","corner","g_p975"]].corr().round(2).to_string())
