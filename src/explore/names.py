import pandas as pd, polars as pl, numpy as np
pd.set_option("display.width", 250); pd.set_option("display.max_rows", 200)
D="data/nfl-big-data-bowl-2027"
R = lambda f: pl.read_csv(f"{D}/{f}", null_values=["NA",""], infer_schema_length=100000).to_pandas()
b = pd.read_parquet("cache/bend_players.parquet").merge(R("players.csv")[["nfl_id","display_name","nfl_position","draft_overall_pick"]], on="nfl_id").merge(R("combine_results.csv")[["nfl_id","combine_weight","forty","three_cone"]], on="nfl_id")
b["bend_resid"] = b.bend - np.polyval(np.polyfit(b.dropna(subset=["bend"]).combine_weight, b.dropna(subset=["bend"]).bend, 1), b.combine_weight)
c = ["display_name","draft_year","nfl_position","draft_overall_pick","combine_weight","forty","three_cone","bend","bend_g","bend_resid","n_turns"]
print(b.sort_values("bend", ascending=False)[c].head(22).round(2).to_string()); print(b.sort_values("bend")[c].head(12).round(2).to_string())
print(b.sort_values("bend_resid", ascending=False)[c].head(12).round(2).to_string())
print("3-cone missing share DL:", b.three_cone.isna().mean().round(3), "forty missing:", b.forty.isna().mean().round(3), "bend available:", b.bend.notna().mean().round(3))
print(b.groupby("draft_year").three_cone.apply(lambda s: s.isna().mean()).round(2).to_dict())
