# Chapter 5. Build a Quantamental Research Database with ArcticDB

## Overview

This chapter teaches you how to build a research-grade database for quantitative and fundamental data using ArcticDB. You will store versioned price data with time-travel capabilities, compute rolling risk metrics against millions of rows, screen for value stocks using historical fundamental ratios, and query millions of options records with sub-second latency. ArcticDB provides the data infrastructure layer that professional quant teams rely on.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `arcticdb` | High-performance versioned time series database used to store, version, query, and time-travel through price, fundamental, and options data |
| `polars` | Lazy DataFrame library used to scan and reshape large Parquet files before loading into ArcticDB |
| `pandas` | Data manipulation and alignment for rolling calculations, pivoting, and preparing data for ArcticDB writes |
| `numpy` | Numerical operations for generating test data, computing rolling covariance, and matrix calculations |
| `matplotlib` | Visualization of rolling beta curves, volatility surfaces, and screening results |
| `yfinance` | Downloads historical price data for portfolio stocks from Yahoo Finance |
| `requests` | HTTP client for fetching fundamental ratio data from Financial Modeling Prep |

## Recipes

1. **Create Bias-Free Historical Datasets with Versioned Data and Time-Travel**
   [Notebook](./05a_create_bias_free_historical_datasets.ipynb)
   Store market data in ArcticDB with automatic versioning, then use time-travel to retrieve exact historical snapshots — preventing look-ahead bias in research.

2. **Compute Rolling Metrics Against Millions of Rows of Historic Price Data**
   [Notebook](./05b_compute_rolling_metrics_against_price_data.ipynb)
   Download multi-year price data, store it in ArcticDB, then compute rolling beta, rolling covariance, and rolling mean return across multiple stocks and window sizes.

3. **Build a Warren Buffett Value Stock Screener with Historical Fundamental Data**
   [Notebook](./05c_build_a_warren_buffet_value_stock_screener.ipynb)
   Load annual financial ratios into ArcticDB and filter for undervalued stocks using classic value metrics like P/E, P/B, debt-to-equity, and current ratio.

4. **Build an Options Data Analytics Query Tool with Millions of Rows of Options Data**
   [Notebook](./05d_build_an_options_data_analytics_query_tool.ipynb)
   Ingest 2.3 million rows of options data into ArcticDB and build query functions to extract volatility curves, filter by delta range, and plot implied volatility across expirations.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
