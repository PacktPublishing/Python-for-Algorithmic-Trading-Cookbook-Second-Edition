# Chapter 11. Assess Backtest Risk and Performance Metrics with Pyfolio

## Overview

This chapter uses Pyfolio Reloaded to evaluate the risk and performance characteristics of a backtest. You will convert Zipline backtest output into Pyfolio-compatible return and position data, generate return and performance analytics, build drawdown and rolling risk visualizations, analyze holdings, leverage, exposure, and sector allocations, and decompose strategy performance down to the individual trade level. These diagnostics provide the evidence needed to determine whether a strategy is robust enough for live deployment.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `pyfolio` | Portfolio analytics library that generates return statistics, drawdown analysis, rolling risk metrics, sector exposure breakdowns, and trade-level performance attribution |
| `pandas` | Data manipulation for reshaping Zipline backtest output into Pyfolio-compatible return series, position DataFrames, and transaction logs |
| `openbb` | Downloads benchmark return data for comparison against strategy performance |

## Recipes

1. **Preparing Zipline Backtest Results for Pyfolio Reloaded**
   [Notebook](./09a_preparing_zipline_backtest_results_for_pyfolio.ipynb)
   Extract returns, positions, and transactions from a Zipline backtest result, reshape them into Pyfolio's required format, and prepare benchmark data for comparative analysis.

2. **Generating Strategy Performance and Return Analytics**
   [Notebook](./09b_generating_strategy_performance_and_return_analytics.ipynb)
   Compute key return statistics including annual return, Sharpe ratio, and volatility, then generate Pyfolio's return analysis tearsheet with cumulative and rolling performance visualizations.

3. **Building a Drawdown and Rolling Risk Analysis**
   [Notebook](./09c_building_a_drawdown_and_rolling_risk_analysis.ipynb)
   Identify the worst drawdown periods, compute drawdown duration and depth metrics, and visualize rolling risk measures including rolling beta, Sharpe ratio, and volatility.

4. **Analyzing Strategy Holdings, Leverage, Exposure, and Sector Allocations**
   [Notebook](./09d_analyzing_strategy_holdings,_leverage,_exposure,_and_sector_allocations.ipynb)
   Examine portfolio concentration, gross and net leverage over time, long-short exposure breakdowns, and sector allocation patterns to assess portfolio construction quality.

5. **Breaking Down Strategy Performance to Trade Level**
   [Notebook](./09e_breaking_down_strategy_performance_to_trade_level.ipynb)
   Decompose strategy returns into individual round-trip trades, compute per-trade PnL and holding period statistics, and analyze profitability distributions across long and short positions.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
