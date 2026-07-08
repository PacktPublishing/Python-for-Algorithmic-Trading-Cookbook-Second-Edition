# Python for Algorithmic Trading Cookbook, 2nd Edition

<a href="https://www.packtpub.com/en-in/product/python-for-algorithmic-trading-cookbook-9781835084700"><img src="https://content.packt.com/B36696/cover_image.jpg?version=1782292516" alt="Python for Algorithmic Trading Cookbook, 2nd Edition" height="256px" align="right"></a>

**Recipes for designing, building, and deploying algorithmic trading strategies with Python**

By [Jason Strimpel](https://pyquantnews.substack.com/) | Published by [Packt](https://www.packtpub.com/en-in/product/python-for-algorithmic-trading-cookbook-9781806662029)

[Buy on Amazon](https://www.amazon.com/Python-Algorithmic-Trading-Cookbook-algorithmic/dp/1806662035/ref=sr_1_2?crid=22QTSU95J3IRI&dib=eyJ2IjoiMSJ9.Uhgo3d821EznNwhNJ5e5qAPW52ny5JKAH49UACQ_BSdJSwtJpTnvY0u_qlS4-ZFkCdmHzzQX9cj-XwwZa6ZZ7XvbZdziIbhbotiY2dVcx0cdopr1DHnLPQlQIEIchTYKYu7vf-sNAmojcn5O9kvp3JZGcis0XV9IEplFZt_PZoWZFUeEMFBlGFolA80V-vRY7qzaOoEBqLPBNxgS65M-YMd0jf87FjiW9aOmdfx3gIg.XaBa7yTSbK4rB7eh5OPS5q5ywCtYP6KDt0K1qjpWjY8&dib_tag=se&keywords=python+for+algorithmic+trading+cookbook&qid=1783487905&sprefix=Python+for+Algorithmic+Trading+Cookbook%2Caps%2C335&sr=8-2)

---

## About This Book

This cookbook takes you from raw market data to live algorithmic trading through 68 hands-on recipes across 15 chapters. The code spans 51 annotated Jupyter notebooks and 17 modular Python trading applications.

The book targets discretionary traders adopting systematic methods, quant developers building production pipelines, and Python programmers entering the algorithmic trading space. Readers should have basic familiarity with Python syntax and libraries like pandas and NumPy.

## What You Will Learn

- Acquire equities, futures, options, and factor data using OpenBB Platform, yfinance, ThetaData, and pandas DataReader
- Process and analyze time series data with pandas, Polars, and DuckDB
- Store and query large datasets with ArcticDB and Parquet
- Build interactive dashboards with Plotly Dash and Streamlit
- Conduct AI-powered market research with LangChain and LlamaIndex
- Engineer alpha factors using PCA, Fama-French models, regression, and technical indicators
- Backtest strategies with VectorBT and Zipline Reloaded
- Evaluate factor quality and portfolio risk with Alphalens Reloaded and Pyfolio Reloaded
- Build a modular trading application on top of the Interactive Brokers API
- Deploy live strategies including factor portfolios, options combos, and intraday mean reversion
- Accelerate quantitative research and trading with GPUs

## Table of Contents

| Chapter | Title | Format | Recipes |
|---------|-------|--------|---------|
| 1 | [Acquire Free Financial Market Data with Cutting-Edge Python Libraries](./01.%20Acquire%20Free%20Financial%20Market%20Data%20with%20Cutting-Edge%20Python%20Libraries/) | Notebooks | 4 |
| 2 | [Analyze and Transform Financial Market Data with pandas](./02.%20Analyze%20and%20Transforming%20Financial%20Market%20Data%20with%20pandas/) | Notebooks | 10 |
| 3 | [Accelerate Financial Market Data Analysis with Parquet, DuckDB, and Polars](./03.%20Accelerate%20Financial%20Market%20Data%20Analysis%20with%20Parquet,%20DuckDB,%20and%20Polars/) | Notebooks | 5 |
| 4 | [Visualize Financial Market Data with Matplotlib and Plotly Dash](./04.%20Visualize%20Financial%20Market%20Data%20with%20Matplotlib%20and%20Plotly%20Dash/) | Notebooks | 4 |
| 5 | [Build a Quantamental Research Database with ArcticDB](./05.%20Build%20a%20Quantamental%20Research%20Database%20with%20ArcticDB/) | Notebooks | 4 |
| 6 | [Conduct Market Research with Advanced AI and Agentic Workflows](./06.%20Conduct%20Market%20Research%20with%20Advanced%20AI%20and%20Agentic%20Workflows/) | Notebooks | 5 |
| 7 | [Build Alpha Factors for Stock Portfolios](./07.%20Build%20Alpha%20Factors%20for%20Stock%20Portfolios/) | Notebooks | 5 |
| 8 | [Vector-Based Backtesting with VectorBT](./08.%20Vector-Based%20Backtesting%20with%20VectorBT/) | Notebooks | 3 |
| 9 | [Event-Based Backtesting Factor Portfolios with Zipline Reloaded](./09.%20Event-Based%20Backtesting%20Factor%20Portfolios%20with%20Zipline%20Reloaded/) | Notebooks | 2 |
| 10 | [Evaluate Factor Risk and Performance With Alphalens](./10.%20Evaluate%20Factor%20Risk%20and%20Performance%20With%20Alphalens/) | Notebooks | 4 |
| 11 | [Assess Backtest Risk and Performance Metrics with Pyfolio](./11.%20Assess%20Backtest%20Risk%20and%20Performance%20Metrics%20with%20Pyfolio/) | Notebooks | 5 |
| 12 | [Set Up the Interactive Brokers Python API](./12.%20Set%20Up%20the%20Interactive%20Brokers%20Python%20API/) | Python apps | 7 |
| 13 | [Manage Orders, Positions, and Portfolios with the IB API](./13.%20Manage%20Orders,%20Positions,%20and%20Portfolios%20with%20the%20IB%20API/) | Python apps | 5 |
| 14 | [Deploy Strategies to a Live Environment](./14.%20Deploy%20Strategies%20to%20a%20Live%20Environment/) | Python apps | 5 |
| 15 | [Advanced Recipes for Market Data and Strategy Management](./15.%20Advanced%20Recipes%20for%20Market%20Data%20and%20Strategy%20Management/) | Python scripts | 4 |

**Total: 72 recipes across 51 Jupyter notebooks, 17 Python trading applications, and 4 GPU-accelerated Python scripts**

## Code Style and Conventions

### No Type Hints

The code in this book deliberately omits type hints for brevity. Recipes prioritize readability and minimal boilerplate so you can focus on the trading logic rather than type annotations. In a production codebase you would add type hints, but in a cookbook context where each recipe is a self-contained example, the extra syntax adds noise without adding clarity.

### Notebook Style (Chapters 1–11, 15)

Chapters 1 through 11 use Jupyter notebooks. Each notebook follows a consistent pattern:

- **Imports at the top.** Every notebook begins with a single cell that imports all required libraries. Standard aliases are used throughout: `pd` for pandas, `np` for NumPy, `plt` for Matplotlib.
- **Minimal abstractions.** Code is written procedurally rather than wrapped in classes or deeply nested functions. This makes each cell self-contained and easy to modify in isolation.
- **Inline comments over docstrings.** Since notebooks have markdown annotation cells above each code cell, the code itself uses short inline comments only where the intent isn't obvious from the code.
- **Display calls for verification.** Notebooks use `print()` and direct variable evaluation to show intermediate results, making it easy to verify each step produces the expected output.

### Application Style (Chapters 12–14)

Chapters 12 through 14 build a modular trading application using standalone Python files. The architecture follows a consistent module structure across all 17 recipe directories:

- **`app.py`** — Entry point. Composes `IBWrapper` and `IBClient` via multiple inheritance, connects to TWS/IB Gateway, and launches the message processing thread.
- **`wrapper.py`** — Callback handler. Implements EWrapper methods to receive market data, order status, position updates, and account information from Interactive Brokers.
- **`client.py`** — Request sender. Extends EClient with convenience methods for requesting data, submitting orders, and querying account state.
- **`contract.py`** — Instrument definitions. Factory functions that return configured IB Contract objects for equities, options, futures, and combos.
- **`order.py`** — Order definitions. Factory functions for market, limit, stop, and combo orders with standard parameterization.
- **`utils.py`** — Shared utilities. Helper functions for data conversion, logging, and database operations.

Each recipe directory (labeled `a.` through `q.`) represents an incremental extension of the same codebase. Recipe `a.` scaffolds the base application; each subsequent recipe adds one capability (contracts, orders, historical data, streaming, order execution, etc.) while preserving the module structure.

### General Conventions

- **Python 3.11** is the target runtime. All notebooks specify `Python 3 (ipykernel)` as the kernel.
- **f-strings** are used for string formatting throughout.
- **List comprehensions** are preferred over `map()`/`filter()` for transformations.
- **`warnings.filterwarnings("ignore")`** is used in notebooks where library deprecation warnings would clutter output without affecting results.
- **No walrus operator (`:=`)**. The code sticks to conventional assignment for maximum readability across skill levels.
- **Explicit over implicit.** Variables are named descriptively (e.g., `momentum_factor`, `rolling_sharpe`, `target_weights`) rather than abbreviated.
- **One concept per cell.** Each notebook code cell performs a single logical operation — one data fetch, one transformation, one visualization — making recipes easy to follow step-by-step.

## Software and Hardware Requirements

Installation instructions for each library are included in the chapter where it's first used.

| Chapter(s) | Software | Version | Notes |
|------------|----------|---------|-------|
| 1–11 | Python | 3.11 | Target runtime for all notebooks |
| 1–11 | Jupyter Notebook | — | Required for all notebook-based chapters |
| 1–11 | pandas | 2+ | Core data manipulation library |
| 1–4 | OpenBB Platform | 4+ | Market data acquisition (equities, futures, options) |
| 1 | pandas DataReader | — | Fama-French factor data |
| 1 | yfinance | — | Yahoo Finance market data (via OpenBB provider) |
| 1 | ThetaData | — | Options market data (requires API key) |
| 2 | NumPy | — | Numerical operations |
| 3 | DuckDB | 1.4.2 | In-process analytical SQL engine |
| 3 | Polars | 1.35.2 | High-performance DataFrame library |
| 3 | PyArrow | — | Parquet file I/O and columnar data format |
| 4 | Matplotlib / Seaborn | — | Static data visualization |
| 4 | Plotly | 6.5.0 | Interactive charts |
| 4 | Streamlit | 1.51.0 | Dashboard framework |
| 5 | ArcticDB | 5.1.1 | Versioned time series database (conda install) |
| 6 | LangChain | 0.3.x | LLM orchestration for market research |
| 6 | LlamaIndex | 0.12.x | Document indexing and retrieval |
| 7 | scikit-learn | — | PCA, regression, and factor model estimation |
| 7 | statsmodels | — | Statistical modeling and Fama-French regression |
| 7 | TA-Lib | — | Technical analysis indicators |
| 8 | VectorBT | 0.28.1 | Vectorized backtesting framework |
| 9 | Zipline Reloaded | 3.1.1 | Event-driven backtesting engine |
| 10 | Alphalens Reloaded | 0.4.6 | Factor performance evaluation |
| 11 | Pyfolio Reloaded | 0.9.9 | Portfolio analytics and risk reporting |
| 12–14 | Interactive Brokers API (`ibapi`) | — | Live trading connectivity |
| 14 | empyrical | — | Real-time performance metrics |
| 14 | exchange_calendars | — | Trading calendar schedules |
| 14 | python-dotenv | — | Environment variable management |
| 15 | RAPIDS cudf.pandas | — | GPU-accelerated pandas operations (requires NVIDIA GPU) |
| 15 | RAPIDS cuml.accel | — | GPU-accelerated scikit-learn estimators (requires NVIDIA GPU) |
| 15 | nx-cugraph | — | GPU-accelerated NetworkX backend (requires NVIDIA GPU) |
| 15 | CVXPY + NVIDIA cuOpt | — | GPU-accelerated convex optimization solver (requires NVIDIA GPU) |

**Operating System:** Windows, macOS, or Linux. ArcticDB requires conda for installation.

## Repository Structure

```
├── 01. Acquire Free Financial Market Data.../     # 4 notebooks
├── 02. Analyze and Transform.../                  # 10 notebooks
├── 03. Accelerate Financial Market Data.../       # 5 notebooks
├── 04. Visualize Financial Market Data.../        # 4 notebooks
├── 05. Build a Quantamental Research.../          # 4 notebooks
├── 06. Conduct Market Research.../                # 5 notebooks
├── 07. Build Alpha Factors.../                    # 5 notebooks
├── 08. Vector-Based Backtesting.../               # 3 notebooks
├── 09. Event-Based Backtesting.../                # 2 notebooks
├── 10. Evaluate Factor Risk.../                   # 4 notebooks
├── 11. Assess Backtest Risk.../                   # 5 notebooks
├── 12. Set Up the Interactive Brokers.../         # 7 trading apps (a–g)
├── 13. Manage Orders, Positions.../               # 5 trading apps (h–l)
├── 14. Deploy Strategies.../                      # 5 trading apps (m–q)
├── 15. Advanced Recipes.../                       # 4 GPU-accelerated scripts
├── LICENSE
└── README.md
```

Each chapter directory contains its own `README.md` with a detailed overview, a Python libraries table, and links to each recipe's notebook or trading application.

## Disclaimer

All code is for educational purposes only. Nothing provided here is financial advice. Use at your own risk.

## Get to Know the Author

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:

- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
