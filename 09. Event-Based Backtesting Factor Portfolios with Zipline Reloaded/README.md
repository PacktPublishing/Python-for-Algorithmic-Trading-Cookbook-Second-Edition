# Chapter 9. Event-Based Backtesting Factor Portfolios with Zipline Reloaded

## Overview

This chapter moves from vector-based to event-based backtesting using Zipline Reloaded. Event-driven frameworks simulate the actual trading process — processing one bar at a time, managing an order book, and tracking slippage and commissions. You will build and backtest a momentum factor strategy and a mean reversion strategy, both using Zipline's pipeline-driven architecture with scheduled monthly rebalancing across a 100-stock long-short portfolio.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `zipline` | Event-driven backtesting framework that provides pipeline-based factor construction, scheduled rebalancing, and full portfolio simulation with realistic order handling |
| `pandas_datareader` | Downloads S&P 500 index data from FRED for benchmark return calculations |
| `pandas` | Data manipulation for processing backtest output, computing benchmark returns, and analyzing performance time series |
| `numpy` | Numerical operations within custom factor definitions and portfolio analytics |

## Recipes

1. **Backtesting a Momentum Factor Strategy with Zipline Reloaded**
   [Notebook](./07a_backtesting_a_momentum_factor_strategy_with_zipline_reloaded.ipynb)
   Build a custom 12-month momentum factor in Zipline, rank stocks by momentum score, and run a monthly-rebalanced long-short portfolio backtest with cumulative return and Sharpe ratio analysis.

2. **Exploring a Mean Reversion Strategy with Zipline Reloaded**
   [Notebook](./07b_exploring_a_mean_reversion_strategy_with_zipline_reloaded.ipynb)
   Construct a mean reversion factor that measures deviation from a 12-month rolling average of monthly returns, then backtest a long-short portfolio that buys losers and sells winners.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
