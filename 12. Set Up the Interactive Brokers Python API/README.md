# Chapter 12. Set Up the Interactive Brokers Python API

## Overview

This chapter builds the foundation for live trading by constructing a modular trading application on top of the Interactive Brokers API. You will scaffold the core app architecture with wrapper, client, and contract modules, define contract and order objects for equities and options, fetch historical market data, request real-time snapshots and streaming tick data, and persist live ticks to a local SQL database. Each recipe extends the same trading-app codebase incrementally.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `ibapi` | Interactive Brokers Python API providing the EWrapper and EClient base classes for receiving market data callbacks and sending requests to TWS/IB Gateway |
| `pandas` | Data manipulation for converting IB API callback data into DataFrames for analysis and storage |
| `sqlite3` | Local SQL database for persisting live tick data with schema management and insert operations |
| `dataclasses` | Python dataclasses for defining structured contract and order parameter objects |

## Recipes

1. **Building an Algorithmic Trading App**
   [Code](./a.%20trading-app/)
   Scaffold the core trading application with separate wrapper, client, contract, order, and utility modules that connect to TWS or IB Gateway.

2. **Creating a Contract Object with the IB API**
   [Code](./b.%20trading-app/)
   Define reusable Contract objects for equities, options, and other instrument types using IB API's contract specification format.

3. **Creating an Order Object with the IB API**
   [Code](./c.%20trading-app/)
   Build Order objects for market, limit, and stop orders with proper parameterization for submission through the IB API.

4. **Fetching Historical Market Data**
   [Code](./d.%20trading-app/)
   Request historical OHLCV bars from Interactive Brokers, handle the asynchronous callback response, and convert the data into a pandas DataFrame.

5. **Getting a Market Data Snapshot**
   [Code](./e.%20trading-app/)
   Request a single point-in-time market data snapshot including bid, ask, last price, and volume from the IB API.

6. **Streaming Live Market Data**
   [Code](./f.%20trading-app/)
   Subscribe to real-time streaming tick data for one or more contracts and process incoming price and size updates via callback handlers.

7. **Storing Live Tick Data in a Local SQL Database**
   [Code](./g.%20trading-app/)
   Persist streaming tick data to a local SQLite database with schema creation, parameterized inserts, and query retrieval.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
