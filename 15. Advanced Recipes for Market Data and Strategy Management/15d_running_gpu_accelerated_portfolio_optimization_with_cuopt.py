# Suppress cupy environment warnings from the cuOpt installation.

import warnings
warnings.filterwarnings("ignore")

# Import CVXPY for convex optimization alongside standard data libraries.
# NVIDIA cuOpt is available as a GPU-accelerated solver backend for CVXPY.

import numpy as np
import pandas as pd
import cvxpy as cp
import time

# Load historical price data and sort by symbol and date.

print("Loading historical prices and selecting universe ...", flush=True)

df = pd.read_parquet(
    "historical-prices.parquet",
    columns=["symbol", "date", "close", "volume"],
)
df["date"] = pd.to_datetime(df["date"])
df = df.sort_values(["symbol", "date"]).reset_index(drop=True)

# Select the top 200 stocks by total trading volume as candidates,
# then narrow to 50 with sufficient history for reliable estimation.

vol_rank = df.groupby("symbol")["volume"].sum().nlargest(200)
candidates = vol_rank.index.tolist()

df = df[df["symbol"].isin(candidates)]
df["return"] = df.groupby("symbol")["close"].pct_change()

# Pivot returns into a wide matrix and clean extreme values.

returns_wide = df.pivot_table(index="date", columns="symbol", values="return")
returns_wide = returns_wide.dropna(axis=1, thresh=int(len(returns_wide) * 0.8))
returns_wide = returns_wide.replace([np.inf, -np.inf], np.nan).fillna(0.0)
returns_wide = returns_wide.clip(-0.5, 0.5)

# Use the first 50 stocks as the investment universe.
# Each row of the return matrix R represents one historical daily scenario.

tickers = returns_wide.columns.tolist()[:50]
R = returns_wide[tickers].values
n_scenarios, n_assets = R.shape

print(f"Universe: {n_assets} stocks | "
      f"{n_scenarios:,} daily scenarios", flush=True)

# Set up the Mean-CVaR portfolio optimization problem.
# CVaR (Conditional Value-at-Risk) measures the average loss in the worst
# (1-alpha) tail of the return distribution. This formulation follows
# Rockafellar & Uryasev (2000) and is solvable as a linear program.

alpha = 0.95
risk_aversion = 5.0

# Compute the expected (mean) return for each asset across all scenarios.

mu = R.mean(axis=0)

# Define the CVXPY decision variables: portfolio weights, VaR threshold,
# and auxiliary slack variables for the CVaR linearization.

w = cp.Variable(n_assets, name="weights")
gamma = cp.Variable(name="VaR")
s = cp.Variable(n_scenarios, name="slack")

# Compute portfolio return for each historical scenario.

portfolio_returns = R @ w

# Define constraints: fully invested, long-only, max 10% per stock,
# and the CVaR linearization constraints.

constraints = [
    cp.sum(w) == 1,
    w >= 0,
    w <= 0.10,
    s >= 0,
    s >= -portfolio_returns - gamma,
]

# Define the objective: maximize expected return minus a risk penalty.
# The CVaR term penalizes portfolios with large tail losses.

expected_return = mu @ w
cvar = gamma + (1.0 / (n_scenarios * (1 - alpha))) * cp.sum(s)

objective = cp.Maximize(expected_return - risk_aversion * cvar)

# Assemble and solve the optimization problem using NVIDIA cuOpt.

problem = cp.Problem(objective, constraints)

print("\nSolving with NVIDIA cuOpt ...", flush=True)
start = time.perf_counter()

problem.solve(solver="CUOPT")

solve_time = time.perf_counter() - start

# Extract the optimal weights and portfolio metrics.

weights = w.value
opt_return = expected_return.value
opt_cvar = cvar.value

# Display the optimization results and top portfolio allocations.

print(f"\n{'='*60}")
print(f"  PORTFOLIO OPTIMIZATION RESULTS")
print(f"  Solver: NVIDIA cuOpt (GPU-accelerated)")
print(f"  Solve time: {solve_time:.2f}s")
print(f"{'='*60}")
print(f"  Expected daily return:  {opt_return*100:.4f}%")
print(f"  Annualized return:      {opt_return*252*100:.2f}%")
print(f"  CVaR (95%):             {opt_cvar*100:.4f}%")
print(f"  Active positions:       {(weights > 0.001).sum()} / {n_assets}")
print(f"{'='*60}")

alloc = pd.Series(weights, index=tickers).sort_values(ascending=False)
top = alloc[alloc > 0.001]
print(f"\n  Top Allocations:")
for ticker, wt in top.head(15).items():
    print(f"    {ticker:<12s} {wt*100:6.2f}%")

print(f"\n  ... {len(top)} total positions")
print(f"{'='*60}\n")
