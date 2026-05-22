# Import NetworkX for graph analytics alongside standard data libraries.
# When launched with "NX_CUGRAPH_AUTOCONFIG=True", all supported NetworkX
# algorithms are transparently dispatched to GPU via the nx-cugraph backend.

import numpy as np
import pandas as pd
import networkx as nx
import time
import os

# Detect whether the nx-cugraph GPU backend is active.

is_gpu = (
    os.environ.get("NX_CUGRAPH_AUTOCONFIG", "").lower() == "true"
    or "cugraph" in nx.config.backend_priority.algos
)

mode = "GPU (nx-cugraph)" if is_gpu else "CPU (networkx)"
print(f"\n{'='*60}", flush=True)
print(f"  MODE: {mode}", flush=True)
print(f"{'='*60}\n", flush=True)

# Load historical price data and sort by symbol and date.

print("Loading parquet and building correlation graph ...", flush=True)

df = pd.read_parquet(
    "historical-prices.parquet",
    columns=["symbol", "date", "close", "volume"],
)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

# Compute daily returns for each symbol.

print("  Computing daily returns ...", flush=True)
df["return"] = df.groupby("symbol")["close"].pct_change()

# Pivot returns into a wide matrix with dates as rows and symbols as columns.
# Drop symbols missing more than half their price history.

print("  Pivoting to wide return matrix ...", flush=True)
returns_wide = df.pivot_table(index="date", columns="symbol", values="return")

threshold = len(returns_wide) * 0.5
returns_wide = returns_wide.dropna(axis=1, thresh=int(threshold))
returns_wide = returns_wide.replace([np.inf, -np.inf], np.nan).fillna(0.0)
returns_wide = returns_wide.clip(-1.0, 1.0)

print(f"  Full matrix: {returns_wide.shape[0]:,} dates x "
      f"{returns_wide.shape[1]:,} symbols", flush=True)

# Select the 10,000 most-traded symbols by total volume
# to build a graph large enough for meaningful GPU speedups.

print("  Selecting top 10,000 most-traded symbols ...", flush=True)
vol_rank = df.groupby("symbol")["volume"].sum()
vol_rank = vol_rank[vol_rank.index.isin(returns_wide.columns)]
top_symbols = vol_rank.nlargest(10_000).index.tolist()
returns_sub = returns_wide[top_symbols]

del df, returns_wide

print(f"  Subsampled matrix: {returns_sub.shape[0]:,} dates x "
      f"{returns_sub.shape[1]:,} symbols", flush=True)

# Compute the pairwise correlation matrix across all selected stocks.

print("  Computing pairwise correlations ...", flush=True)
corr_matrix = returns_sub.corr().values
tickers = returns_sub.columns.tolist()

del returns_sub

# Threshold at |correlation| > 0.3 to create edges between correlated pairs.
# Use absolute correlation as edge weight so all weights are positive.

print("  Thresholding at |corr| > 0.3 and building edge list ...", flush=True)
abs_corr = np.abs(corr_matrix)
rows, cols = np.where(np.triu(abs_corr > 0.3, k=1))
edge_df = pd.DataFrame({
    "source": [tickers[r] for r in rows],
    "target": [tickers[c] for c in cols],
    "weight": abs_corr[rows, cols].astype(float),
})

del abs_corr, corr_matrix

# Build a NetworkX graph from the edge list.

print("  Building NetworkX graph ...", flush=True)
G = nx.from_pandas_edgelist(edge_df, "source", "target", edge_attr="weight")
print(f"  Nodes: {G.number_of_nodes():,} | "
      f"Edges: {G.number_of_edges():,}", flush=True)

print(f"\nStarting benchmark ...\n", flush=True)

timings = {}

# Detect communities of correlated stocks using the Louvain algorithm.
# Stocks within the same community tend to move together.

print("[1/3] Detecting communities via Louvain ...", flush=True)
t = time.perf_counter()

communities = nx.community.louvain_communities(G, seed=42)

timings["1_louvain"] = time.perf_counter() - t
print(f"       Communities found: {len(communities)}", flush=True)
sizes = sorted([len(c) for c in communities], reverse=True)
print(f"       Largest 5: {sizes[:5]}", flush=True)
print(f"       Done  |  {timings['1_louvain']:.1f}s", flush=True)

# Compute weighted PageRank to identify the most systemically
# connected stocks in the correlation network.

print("[2/3] Computing PageRank (weighted) ...", flush=True)
t = time.perf_counter()

pagerank = nx.pagerank(G, weight="weight")

timings["2_pagerank"] = time.perf_counter() - t
top_5_pr = sorted(pagerank.items(), key=lambda x: x[1], reverse=True)[:5]
print(f"       Top 5: {[t[0] for t in top_5_pr]}", flush=True)
print(f"       Done  |  {timings['2_pagerank']:.1f}s", flush=True)

# Compute betweenness centrality to find stocks that serve as bridges
# between different clusters in the correlation network.

print("[3/3] Computing betweenness centrality ...", flush=True)
t = time.perf_counter()

betweenness = nx.betweenness_centrality(G)

timings["3_betweenness"] = time.perf_counter() - t
top_5_bc = sorted(betweenness.items(), key=lambda x: x[1], reverse=True)[:5]
print(f"       Top 5: {[t[0] for t in top_5_bc]}", flush=True)
print(f"       Done  |  {timings['3_betweenness']:.1f}s", flush=True)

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
print(f"  {'Graph':<35} "
      f"{f'{G.number_of_nodes():,}N / {G.number_of_edges():,}E':>8}",
      flush=True)
print(f"{'='*60}\n", flush=True)
