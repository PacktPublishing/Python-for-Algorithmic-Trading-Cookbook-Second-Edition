# Chapter 15. Advanced Recipes for Market Data and Strategy Management

## Overview

This chapter demonstrates how to use NVIDIA's RAPIDS ecosystem to GPU-accelerate common financial data workflows. You will wrangle 267 million rows of market data with cudf.pandas, train machine learning models on 2 million stock-day observations with cuml.accel, build and analyze a 10,000-node asset correlation network with nx-cugraph, and solve a Mean-CVaR portfolio optimization problem with NVIDIA cuOpt. Each recipe uses a zero-code-change accelerator that transparently dispatches standard Python library calls to the GPU.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `pandas` / `cudf.pandas` | DataFrame operations for sorting, grouping, merging, and aggregating 267M rows of global equity data — transparently GPU-accelerated when launched with `python -m cudf.pandas` |
| `scikit-learn` / `cuml.accel` | Random Forest regression, classification, and KMeans clustering on 2M-row feature matrices — transparently GPU-accelerated when launched with `python -m cuml.accel` |
| `networkx` / `nx-cugraph` | Graph construction and analytics (Louvain community detection, PageRank, betweenness centrality) on a 10,000-node correlation network — GPU-accelerated via the nx-cugraph backend |
| `cvxpy` / `cuopt` | Convex portfolio optimization using the Mean-CVaR formulation solved with NVIDIA cuOpt as a GPU-accelerated solver backend |
| `numpy` | Numerical operations for feature engineering, correlation computation, and array manipulation |

## Recipes

1. **Accelerating Large-Scale Financial Data Wrangling with cuDF**
   [Script](./15a_accelerating_large_scale_financial_data_wrangling_with_cudf.py)
   Sort, compute returns, merge sector mappings, and aggregate statistics across 267M rows of global equity data using pandas operations transparently dispatched to the GPU via cudf.pandas.

2. **Speeding Up Factor Model Training with cuML**
   [Script](./15b_speeding_up_factor_model_training_with_cuml.py)
   Engineer lagged return and volume features, train a 100-tree Random Forest return predictor, cluster 2M observations into market regimes with KMeans, and classify return direction — all using scikit-learn's API accelerated by cuml.accel.

3. **Building GPU-Accelerated Asset Correlation Networks with cuGraph**
   [Script](./15c_building_gpu_accelerated_asset_correlation_networks_with_cugraph.py)
   Compute pairwise correlations across 10,000 stocks, construct a thresholded correlation graph, and run Louvain community detection, PageRank, and betweenness centrality using NetworkX dispatched to the GPU via nx-cugraph.

4. **Running GPU-Accelerated Portfolio Optimization with cuOpt**
   [Script](./15d_running_gpu_accelerated_portfolio_optimization_with_cuopt.py)
   Formulate a Mean-CVaR portfolio optimization problem with long-only and position-limit constraints, and solve it using CVXPY with NVIDIA cuOpt as the GPU-accelerated solver backend.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
