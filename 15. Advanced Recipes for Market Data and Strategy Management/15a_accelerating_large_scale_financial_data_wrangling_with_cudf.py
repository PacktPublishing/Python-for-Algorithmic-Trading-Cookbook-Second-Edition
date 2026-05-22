# Import standard data libraries and system utilities for mode detection.

import numpy as np
import pandas as pd
import time
import sys

# Detect whether the script is running under the cudf.pandas GPU accelerator.
# When launched with "python -m cudf.pandas", all pandas operations are
# transparently dispatched to the GPU with automatic CPU fallback.

try:
    is_gpu = "cudf_pandas" in sys.modules or "cudf.pandas" in sys.modules
except Exception:
    is_gpu = False

mode = "GPU (cudf.pandas)" if is_gpu else "CPU (pandas)"
print(f"\n{'='*60}")
print(f"  MODE: {mode}")
print(f"{'='*60}\n")

# Load historical price data for 86,000+ global equities from a parquet file.
# This step is not timed because parquet I/O is disk-bound, not CPU vs GPU.

print("Loading parquet file ...")

df = pd.read_parquet(
    "historical-prices.parquet",
    columns=["symbol", "date", "close", "volume"],
)
df["date"] = pd.to_datetime(df["date"])

# Build a synthetic sector mapping to simulate a real-world join operation.

np.random.seed(42)
symbols = df["symbol"].unique()
sector_map = pd.DataFrame({
    "symbol": symbols,
    "sector": np.random.choice(
        ["Tech", "Health", "Financials", "Energy", "Consumer", "Industrials"],
        size=len(symbols),
    ),
})

print(f"Rows: {len(df):,}  |  Symbols: {len(symbols):,}")
print(f"\nStarting benchmark ...\n")

timings = {}

# Sort the full dataset by symbol and date to prepare for time-series operations.

print("[1/8] Sorting 267M rows by symbol + date ...")
t = time.perf_counter()

df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

timings["1_sort"] = time.perf_counter() - t
print(f"       Done  |  {timings['1_sort']:.1f}s")

# Compute daily percentage returns for each symbol using grouped pct_change.

print("[2/8] Computing daily returns for 86k symbols ...")
t = time.perf_counter()

df["return_1d"] = df.groupby("symbol")["close"].pct_change()

timings["2_returns"] = time.perf_counter() - t
print(f"       Done  |  {timings['2_returns']:.1f}s")

# Compute dollar volume (close * volume) and re-sort by date and liquidity.

print("[3/8] Computing dollar volume and re-sorting ...")
t = time.perf_counter()

df["dollar_vol"] = df["close"] * df["volume"]
df = df.sort_values(
    ["date", "dollar_vol"], ascending=[True, False]
).reset_index(drop=True)

timings["3_dollar_sort"] = time.perf_counter() - t
print(f"       Done  |  {timings['3_dollar_sort']:.1f}s")

# Join the sector mapping onto the main DataFrame via a left merge on symbol.

print("[4/8] Mapping 86k symbols to sectors ...")
t = time.perf_counter()

df = df.merge(sector_map, on="symbol", how="left")

timings["4_merge"] = time.perf_counter() - t
print(f"       Done  |  {timings['4_merge']:.1f}s")

# Aggregate five daily statistics per sector: mean return, total volume,
# stock count, and the best and worst single-stock returns.

print("[5/8] Aggregating sector-level daily stats (5 metrics) ...")
t = time.perf_counter()

sector_daily = df.groupby(["date", "sector"]).agg(
    mean_return=("return_1d", "mean"),
    total_volume=("volume", "sum"),
    num_stocks=("symbol", "count"),
    max_return=("return_1d", "max"),
    min_return=("return_1d", "min"),
).reset_index()

timings["5_sector_agg"] = time.perf_counter() - t
print(f"       Rows: {len(sector_daily):,}  |  {timings['5_sector_agg']:.1f}s")

# Compute per-symbol summary statistics across their full history.

print("[6/8] Computing per-symbol summary stats (5 metrics) ...")
t = time.perf_counter()

symbol_stats = df.groupby("symbol").agg(
    mean_return=("return_1d", "mean"),
    std_return=("return_1d", "std"),
    mean_volume=("volume", "mean"),
    total_dollar_vol=("dollar_vol", "sum"),
    num_days=("date", "count"),
).reset_index()

timings["6_symbol_stats"] = time.perf_counter() - t
print(f"       Symbols: {len(symbol_stats):,}  |  {timings['6_symbol_stats']:.1f}s")

# Merge the per-symbol volatility back onto the main DataFrame
# and flag stocks in the top 10% by historical return volatility.

print("[7/8] Merging stats back and flagging high-vol names ...")
t = time.perf_counter()

df = df.merge(symbol_stats[["symbol", "std_return"]], on="symbol", how="left")
vol_threshold = df["std_return"].quantile(0.9)
df["high_vol"] = df["std_return"] > vol_threshold

timings["7_vol_flag"] = time.perf_counter() - t
n_high = df["high_vol"].sum()
print(f"       {n_high:,} high-vol rows flagged  |  {timings['7_vol_flag']:.1f}s")

# Count rows per sector and compute daily market breadth
# (the number of unique symbols trading each day).

print("[8/8] Computing sector distribution and daily breadth ...")
t = time.perf_counter()

sector_counts = df["sector"].value_counts()
daily_breadth = df.groupby("date")["symbol"].nunique()

timings["8_counts"] = time.perf_counter() - t
print(f"       Done  |  {timings['8_counts']:.1f}s")

# Print a summary table of per-step timings and the overall total.

total = sum(timings.values())

print(f"\n{'='*60}")
print(f"  RESULTS — {mode}")
print(f"{'='*60}")
print(f"  {'Step':<35} {'Time':>8}")
print(f"  {'-'*35} {'-'*8}")
for key, val in timings.items():
    label = key.split("_", 1)[1].replace("_", " ").title()
    print(f"  {label:<35} {val:>7.1f}s")
print(f"  {'-'*35} {'-'*8}")
print(f"  {'TOTAL':<35} {total:>7.1f}s")
print(f"  {'Final shape':<35} {str(df.shape):>8}")
print(f"{'='*60}\n")
