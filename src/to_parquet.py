import sys, polars as pl
D = sys.argv[1]
for f in ["player_play", "game_tracking_2023", "game_tracking_2024", "game_tracking_2025"]:
    lf = pl.scan_csv(f"{D}/{f}.csv", null_values=["NA", ""], infer_schema_length=200000)
    lf.sink_parquet(f"cache/{f}.parquet")
    print(f, pl.scan_parquet(f"cache/{f}.parquet").select(pl.len()).collect().item())
