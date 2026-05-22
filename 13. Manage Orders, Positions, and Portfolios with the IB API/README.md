# Chapter 13. Manage Orders, Positions, and Portfolios with the IB API

## Overview

This chapter extends the trading application to handle order execution, position tracking, and portfolio management through the Interactive Brokers API. You will submit and manage orders with status tracking, retrieve account-level portfolio summaries, inspect individual position details including P&L, and compute portfolio-level profit and loss. Each recipe builds on the modular trading-app architecture established in the previous chapter.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `ibapi` | Interactive Brokers Python API providing order submission, execution reporting, position queries, and account summary callbacks |
| `pandas` | Data manipulation for organizing position, portfolio, and P&L data into structured DataFrames |
| `sqlite3` | Local SQL database for persisting order status, position snapshots, and portfolio state |
| `dataclasses` | Python dataclasses for structured order and position parameter objects |

## Recipes

1. **Executing Orders with the IB API**
   [Code](./h.%20trading-app/)
   Submit market and limit orders through the IB API, handle order status callbacks, and track execution fills and commission reports.

2. **Getting Details About Your Portfolio**
   [Code](./i.%20trading-app/)
   Request account summary data from Interactive Brokers including net liquidation value, buying power, and margin requirements.

3. **Inspecting Positions and Position Details**
   [Code](./j.%20trading-app/)
   Query current positions across all accounts, retrieve per-position details including average cost and market value, and organize the data for analysis.

4. **Managing Open Orders and Order Status**
   [Code](./k.%20trading-app/)
   Monitor open order status, handle partial fills, and manage order modifications and cancellations through the IB API callback system.

5. **Computing Portfolio Profit and Loss**
   [Code](./l.%20trading-app/)
   Calculate realized and unrealized P&L at the position and portfolio level using IB API account update callbacks and local computation.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
