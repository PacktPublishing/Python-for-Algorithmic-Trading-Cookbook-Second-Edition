# Chapter 2. Analyze and Transform Financial Market Data with pandas

## Overview

This chapter builds your fluency with pandas for financial data analysis. You will work with index types, construct DataFrames, compute returns and volatility, resample across time frames, handle missing data, and apply custom functions. These are the core data manipulation skills used in every stage of an algorithmic trading workflow — from signal generation to portfolio construction.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `pandas` | Primary library for creating, manipulating, selecting, resampling, and transforming financial time series data |
| `numpy` | Provides vectorized numerical operations for computing log returns, handling NaN values, and generating random data |
| `openbb` | Downloads historical equity prices and options chain data used as source material for pandas operations |

## Recipes

1. **Diving into pandas Index Types**
   [Notebook](./02a_diving_into_pandas_index_types.ipynb)
   Explore the pandas Index types critical to financial data — including DatetimeIndex, PeriodIndex, timezone-aware indexes, and MultiIndex for multi-asset datasets.

2. **Building pandas Series and DataFrames**
   [Notebook](./02b_building_pandas_series_and_dataframes.ipynb)
   Construct Series and DataFrames from random data, live market data, and options chains, then organize them with single and multi-level indexes.

3. **Manipulating and Transforming DataFrames**
   [Notebook](./02c_manipulating_and_transforming_dataframes.ipynb)
   Add computed columns, concatenate DataFrames, pivot and group data, join options call and put data by strike, and aggregate open interest across expirations.

4. **Examining and Selecting Data from DataFrames**
   [Notebook](./02d_examining_and_selecting_data_from_dataframes.ipynb)
   Use loc, iloc, boolean masks, date slicing, and query methods to select and filter financial time series data efficiently.

5. **Calculating Asset Returns Using pandas**
   [Notebook](./02e_calculating_asset_returns_using_pandas.ipynb)
   Compute simple and compound (log) returns from price data, including multi-period and monthly frequency returns.

6. **Measuring the Volatility of a Return Series**
   [Notebook](./02f_measuring_the_volatility_of_a_return_series.ipynb)
   Calculate daily, monthly, and quarterly annualized volatility from a return series, plus rolling volatility for dynamic risk monitoring.

7. **Generating a Cumulative Return Series**
   [Notebook](./02g_generating_a_cumulative_return_series.ipynb)
   Build cumulative return series from both simple and log returns to visualize total strategy or asset performance over time.

8. **Resampling Data for Different Time Frames**
   [Notebook](./02h_resampling_data_for_different_time_frames.ipynb)
   Convert intraday data to hourly OHLC bars, resample to different frequencies, and align data to business day or period-based calendars.

9. **Addressing Missing Data Issues**
   [Notebook](./02i_addressing_missing_data_issues.ipynb)
   Reindex price data to a full calendar, then fill gaps using forward-fill, back-fill, linear interpolation, and cubic spline methods.

10. **Applying Custom Functions to Analyze Time Series Data**
    [Notebook](./02j_applying_custom_functions_to_analyze_time_series_data.ipynb)
    Apply lambda functions and custom row-wise functions to compute trading range, validate OHLC data integrity, and create parameterized features.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
