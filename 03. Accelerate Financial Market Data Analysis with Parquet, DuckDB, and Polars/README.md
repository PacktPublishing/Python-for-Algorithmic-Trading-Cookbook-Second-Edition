# Chapter 3. Accelerate Financial Market Data Analysis with Parquet, DuckDB, and Polars

## Overview

This chapter introduces the modern high-performance data stack for algorithmic trading. You will convert CSV market data to Parquet for fast columnar storage, use asynchronous Python to download thousands of symbols in parallel, manipulate large datasets with Polars' lazy evaluation engine, run analytical SQL queries with DuckDB, and build a versioned data lake with DuckLake. These tools let you work with datasets that would choke pandas.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `polars` | High-performance DataFrame library with lazy evaluation for cleaning and transforming millions of rows of market data |
| `duckdb` | In-process analytical SQL engine used for ad hoc queries, joins, and aggregations over Parquet files and Polars DataFrames |
| `pyarrow` | Apache Arrow backend that powers fast Parquet file reads and writes |
| `aiohttp` | Async HTTP client for downloading market data from REST APIs at high concurrency |
| `requests` | Synchronous HTTP client for API calls to Financial Modeling Prep |
| `pandas` | Used for comparison benchmarks and interoperability with Polars and DuckDB |
| `nest_asyncio` | Patches the event loop to allow async code inside Jupyter notebooks |
| `tqdm` | Progress bar for tracking long-running download and conversion operations |

## Recipes

1. **Convert CSV Files into Parquet for Efficient Storage**
   [Notebook](./03a_convert_csv_files_into_parquet_for_efficient_storage.ipynb)
   Download market data as CSV, convert to Parquet format for columnar compression and fast reads, and benchmark the performance difference.

2. **Use Asynchronous Python to Speed Up Processing**
   [Notebook](./03b_use_asynchronous_python_to_speed_up_processing.ipynb)
   Build an async download pipeline with rate limiting and concurrency control to fetch thousands of stock price histories in parallel.

3. **Manipulate Financial Market Data with Polars**
   [Notebook](./03c_manipulate_financial_market_data_with_polars.ipynb)
   Clean and transform a large price dataset using Polars' lazy evaluation pipeline — rename columns, filter exchanges, standardize types, and handle missing data without loading everything into memory at once.

4. **Integrate Polars with DuckDB for Analysis**
   [Notebook](./03d_integrate_polars_with_duckdb_for_analysis.ipynb)
   Register Polars DataFrames in DuckDB and run SQL queries for symbol-level statistics, rolling analytics, and filtered price extraction.

5. **Build a High-Performance Datalake Over Parquet Files with DuckLake**
   [Notebook](./03e_build_a_high_performance_datalake_over_parquet_files_with_ducklake.ipynb)
   Create a managed data lake using DuckLake that provides schema management, table creation, and SQL access over raw Parquet files for fundamentals and price data.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
