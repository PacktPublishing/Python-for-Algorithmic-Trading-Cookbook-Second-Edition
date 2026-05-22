# Chapter 10. Evaluate Factor Risk and Performance with Alphalens

## Overview

This chapter uses Alphalens Reloaded to rigorously evaluate whether a trading factor has predictive power. You will prepare Zipline backtest output for Alphalens, compute the Information Coefficient to measure factor predictiveness, analyze return performance across factor quantiles, and measure turnover to estimate trading costs. These diagnostics determine whether a factor is worth deploying in a live portfolio.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `alphalens` | Factor analysis library that computes IC, quantile returns, factor return attribution, turnover, and rank autocorrelation from factor values and forward returns |
| `pandas` | Data manipulation for reshaping Zipline output into the (date, asset) MultiIndex format that Alphalens requires |

## Recipes

1. **Preparing Backtest Results for Alphalens**
   [Notebook](./08a_preparing_backtest_results_for_alphalens.ipynb)
   Extract price and factor data from a Zipline backtest, reshape them into Alphalens' required format, and compute clean factor-and-forward-return data across 5, 10, 21, and 63-day horizons.

2. **Evaluating the Information Coefficient**
   [Notebook](./08b_evaluating_the_information_coefficient.ipynb)
   Compute the daily Information Coefficient (Spearman rank correlation between factor values and forward returns), generate summary statistics, and visualize IC trends by period and quarter.

3. **Examining Factor Return Performance**
   [Notebook](./08c_examining_factor_return_performance.ipynb)
   Compute factor-weighted and equal-weighted returns, compare cumulative performance, analyze return spreads across quantiles, and estimate factor alpha and beta.

4. **Evaluating Factor Turnover**
   [Notebook](./08d_evaluating_factor_turnover.ipynb)
   Measure quantile turnover to estimate rebalancing frequency and trading costs, then compute factor rank autocorrelation to assess how stable factor rankings remain over time.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
