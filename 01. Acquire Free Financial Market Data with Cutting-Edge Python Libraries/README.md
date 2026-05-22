# Chapter 1. Acquire Free Financial Market Data with Cutting-Edge Python Libraries

## Overview

This chapter teaches you how to acquire financial market data from free sources using Python. You will download historical stock prices, futures curves, options chains, and academic factor data using the OpenBB Platform and pandas_datareader. By the end, you'll have a repeatable workflow for sourcing the market data that powers every downstream analysis, backtest, and live trading system.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `openbb` | Unified API for downloading equity prices, futures curves, options chains, and fundamental data from providers like Yahoo Finance, CBOE, and Finviz |
| `pandas` | Core data manipulation library used to structure and inspect all downloaded market data |
| `pandas_datareader` | Provides access to the Fama-French factor data library hosted by Kenneth French |

## Recipes

1. **Working with Stock Market Data with the OpenBB Platform**
   [Notebook](./01a_working_with_stock_market_data_with_the_openbb_platform.ipynb)
   Download historical equity prices, fundamental metrics, and industry comparisons using the OpenBB Platform with free data providers.

2. **Fetching Historic Futures Data with the OpenBB Platform**
   [Notebook](./01b_fetching_historic_futures_data_with_the_openbb_platform.ipynb)
   Retrieve futures curves and historical settlement prices for VIX contracts, then visualize the term structure to identify contango or backwardation.

3. **Navigating Options Market Data with the OpenBB Platform**
   [Notebook](./01c_navigating_options_market_data_with_the_openbb_platform.ipynb)
   Download the complete options chain for an equity, inspect the available fields, and plot historical price data for a specific options contract.

4. **Harnessing Factor Data Using pandas_datareader**
   [Notebook](./01d_harnessing_factor_data_using_pandas_datareader.ipynb)
   Download Fama-French three-factor model data in monthly and annual frequencies, which serves as the foundation for factor-based portfolio analysis.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
