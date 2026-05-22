# Chapter 14. Deploy Strategies to a Live Environment

## Overview

This chapter brings everything together by deploying complete trading strategies to a live environment through the Interactive Brokers API. You will compute real-time performance and risk indicators, execute portfolio rebalancing based on target weights, deploy a monthly factor portfolio strategy, trade an options combo strategy, and run an intraday multi-asset mean reversion strategy. Each recipe produces a self-contained, production-ready trading application.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `ibapi` | Interactive Brokers Python API for live order execution, position management, and real-time market data streaming |
| `zipline` | Provides the Pipeline API and factor definitions used to generate portfolio target weights for the monthly factor strategy |
| `empyrical` | Computes real-time performance metrics including Sharpe ratio, max drawdown, and cumulative returns from live P&L data |
| `exchange_calendars` | Provides trading calendar schedules to determine market open/close times and valid trading days for strategy scheduling |
| `pandas` | Data manipulation for portfolio state tracking, target weight calculations, and trade blotter management |
| `numpy` | Numerical operations for signal computation, position sizing, and risk calculations |
| `dotenv` | Loads environment variables from `.env` files for API credentials and configuration management |
| `sqlite3` | Local SQL database for persisting live trade logs, position snapshots, and strategy state |

## Recipes

1. **Calculating Real-Time Key Performance and Risk Indicators**
   [Code](./m.%20trading-app/)
   Compute live Sharpe ratio, cumulative return, max drawdown, and volatility from streaming P&L data using empyrical's performance functions.

2. **Sending Orders Based on Portfolio Targets**
   [Code](./n.%20trading-app/)
   Compare current positions against target portfolio weights, compute the required trades, and submit rebalancing orders through the IB API.

3. **Deploying a Monthly Factor Portfolio Strategy**
   [Code](./o.%20trading-app/)
   Run a Zipline Pipeline to generate monthly factor scores, convert them into target portfolio weights, and execute the rebalancing trades through Interactive Brokers.

4. **Deploying an Options Combo Strategy**
   [Code](./p.%20trading-app/)
   Define multi-leg options combo contracts, compute strategy signals, and execute combo orders through the IB API with proper leg construction.

5. **Deploying an Intraday Multi-Asset Mean Reversion Strategy**
   [Code](./q.%20trading-app/)
   Stream real-time price data across multiple assets, compute intraday mean reversion signals, and execute trades with position limits and risk controls.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
