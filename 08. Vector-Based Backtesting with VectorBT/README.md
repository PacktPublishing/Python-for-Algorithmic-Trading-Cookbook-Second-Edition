# Chapter 8. Vector-Based Backtesting with VectorBT

## Overview

This chapter introduces vector-based backtesting, which uses array operations to simulate thousands of strategy parameter combinations in seconds. You will build moving average crossover strategies, run walk-forward optimization to avoid overfitting, and implement a custom SuperTrend indicator with parameter grid search using VectorBT and VectorBT Pro. Vector-based backtesting is the fastest way to evaluate technical strategy ideas before committing to event-driven simulation.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `vectorbt` | Vector-based backtesting framework for building, simulating, and analyzing technical trading strategies at high speed |
| `vectorbtpro` | Pro version of VectorBT with custom indicator factories, advanced plotting, and parameter optimization tools |
| `talib` | TA-Lib technical analysis library providing the ATR and median price functions used in the SuperTrend indicator |
| `numba` | JIT compiler that accelerates the SuperTrend band calculation loop to near-C performance |
| `numpy` | Array operations for parameter grids, window ranges, and numerical computations |
| `pandas` | Data manipulation for price series and portfolio results |
| `scipy` | Statistical testing (t-test) for comparing in-sample and out-of-sample Sharpe ratios in walk-forward optimization |

## Recipes

1. **Building Technical Strategies with VectorBT**
   [Notebook](./06a_building_technical_strategies_with_vectorbt.ipynb)
   Build a moving average crossover strategy on FAANG stocks, generate entry and exit signals, evaluate portfolio statistics, and compare strategy returns against buy-and-hold using range splits.

2. **Conducting Walk-Forward Optimization with VectorBT**
   [Notebook](./06b_conducting_walk-forward_optimization_with_vectorbt.ipynb)
   Implement walk-forward optimization by splitting data into rolling in-sample and out-of-sample windows, optimizing parameters on each in-sample period, and statistically testing whether out-of-sample performance holds up.

3. **Optimizing the SuperTrend Strategy with VectorBT Pro**
   [Notebook](./06c_optimizing_the_supertrend_strategy_with_vectorbt_pro.ipynb)
   Build a custom SuperTrend indicator using VectorBT Pro's indicator factory, then run a full parameter grid search over period and multiplier combinations with heatmap visualization.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
