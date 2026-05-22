# Import standard data and ML libraries using the scikit-learn API.
# When launched with "python -m cuml.accel", all sklearn estimators are
# transparently routed to GPU-optimized cuML implementations.

import numpy as np
import pandas as pd
import time
import sys
from sklearn.cluster import KMeans
from sklearn.ensemble import RandomForestRegressor
from sklearn.ensemble import RandomForestClassifier

# Detect whether the script is running under the cuml.accel GPU accelerator.

try:
    is_gpu = "cuml.accel" in sys.modules or "cuml" in sys.modules
except Exception:
    is_gpu = False

mode = "GPU (cuml.accel)" if is_gpu else "CPU (scikit-learn)"
print(f"\n{'='*60}", flush=True)
print(f"  MODE: {mode}", flush=True)
print(f"{'='*60}\n", flush=True)

# Load historical price data and sort by symbol and date.

print("Loading parquet and engineering features ...", flush=True)

df = pd.read_parquet(
    "historical-prices.parquet",
    columns=["symbol", "date", "close", "volume"],
)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

# Compute daily returns and create lagged return features for each symbol.
# These lags capture short-term momentum and mean-reversion signals.

print("  Computing returns and lagged features ...", flush=True)
df["return_1d"] = df.groupby("symbol")["close"].pct_change()

for lag in [1, 2, 3, 5, 10]:
    df[f"ret_lag_{lag}"] = df.groupby("symbol")["return_1d"].shift(lag)

# Compute a volume z-score per symbol to normalize trading activity
# across stocks with different average volume levels.

print("  Computing volume z-scores ...", flush=True)
vol_mean = df.groupby("symbol")["volume"].transform("mean")
vol_std = df.groupby("symbol")["volume"].transform("std")
df["vol_zscore"] = ((df["volume"] - vol_mean) / vol_std).fillna(0.0)

# Create the prediction target: next-day return for each stock.

df["target"] = df.groupby("symbol")["return_1d"].shift(-1)

# Drop rows with missing values and clip extreme outliers.

df = df.replace([np.inf, -np.inf], np.nan).dropna().reset_index(drop=True)

feature_cols = ["return_1d", "ret_lag_1", "ret_lag_2", "ret_lag_3",
                "ret_lag_5", "ret_lag_10", "vol_zscore"]

for col in feature_cols + ["target"]:
    df[col] = df[col].clip(-10.0, 10.0)

# Sample 2 million rows to create a feature matrix large enough
# for meaningful GPU acceleration while fitting in memory.

print("  Sampling 2M rows ...", flush=True)
np.random.seed(42)
sample_idx = np.random.choice(
    len(df), size=min(2_000_000, len(df)), replace=False
)
sample_idx.sort()

X = df.loc[sample_idx, feature_cols].values.astype(np.float32)
y = df.loc[sample_idx, "target"].values.astype(np.float32)

del df
print(f"Feature matrix: {X.shape[0]:,} rows x {X.shape[1]} features", flush=True)

# Run a small warmup fit for each estimator to exclude one-time
# JIT compilation overhead from the benchmark timings.

print("Warming up estimators ...", flush=True)
_Xw, _yw = X[:100], y[:100]
KMeans(n_clusters=2, n_init=1, max_iter=1).fit(_Xw)
RandomForestRegressor(n_estimators=5, max_depth=3).fit(_Xw, _yw)
RandomForestClassifier(n_estimators=5, max_depth=3).fit(
    _Xw, (_yw > 0).astype(np.int32)
)

print(f"\nStarting benchmark ...\n", flush=True)

timings = {}

# Train a 100-tree Random Forest regressor to predict next-day returns
# from lagged return and volume features.

print("[1/3] Training Random Forest return predictor (100 trees) ...", flush=True)
t = time.perf_counter()

rf = RandomForestRegressor(n_estimators=100, max_depth=12, max_features=1.0)
rf.fit(X, y)
rf_preds = rf.predict(X)

timings["1_random_forest"] = time.perf_counter() - t
print(f"       Feature importances: "
      f"{np.sort(rf.feature_importances_)[::-1][:3].round(4)}", flush=True)
print(f"       Done  |  {timings['1_random_forest']:.1f}s", flush=True)

# Cluster 2 million stock-day observations into 20 market regimes
# using KMeans with 50 random initializations for stability.

print("[2/3] Clustering 2M observations into 20 regimes (n_init=50) ...",
      flush=True)
t = time.perf_counter()

kmeans = KMeans(n_clusters=20, random_state=42, n_init=50)
kmeans.fit(X)
labels = kmeans.labels_

timings["2_kmeans"] = time.perf_counter() - t
print(f"       Cluster sizes (top 5): "
      f"{np.sort(np.bincount(labels))[::-1][:5]}", flush=True)
print(f"       Done  |  {timings['2_kmeans']:.1f}s", flush=True)

# Train a 100-tree Random Forest classifier to predict whether
# next-day returns will be positive or negative.

print("[3/3] Training Random Forest classifier (100 trees, up/down) ...",
      flush=True)
t = time.perf_counter()

y_dir = (y > 0).astype(np.int32)
rfc = RandomForestClassifier(n_estimators=100, max_depth=12, max_features=1.0)
rfc.fit(X, y_dir)
rfc_preds = rfc.predict(X)

timings["3_rf_classifier"] = time.perf_counter() - t
accuracy = (rfc_preds == y_dir).mean()
print(f"       Training accuracy: {accuracy:.4f}", flush=True)
print(f"       Done  |  {timings['3_rf_classifier']:.1f}s", flush=True)

# Print a summary table of per-step timings and the overall total.

total = sum(timings.values())

print(f"\n{'='*60}", flush=True)
print(f"  RESULTS — {mode}", flush=True)
print(f"{'='*60}", flush=True)
print(f"  {'Step':<35} {'Time':>8}", flush=True)
print(f"  {'-'*35} {'-'*8}", flush=True)
for key, val in timings.items():
    label = key.split("_", 1)[1].replace("_", " ").title()
    print(f"  {label:<35} {val:>7.1f}s", flush=True)
print(f"  {'-'*35} {'-'*8}", flush=True)
print(f"  {'TOTAL':<35} {total:>7.1f}s", flush=True)
print(f"  {'Feature matrix':<35} {str(X.shape):>8}", flush=True)
print(f"{'='*60}\n", flush=True)
