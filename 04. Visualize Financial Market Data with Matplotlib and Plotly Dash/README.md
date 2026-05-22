# Chapter 4. Visualize Financial Market Data with Matplotlib and Plotly Dash

## Overview

This chapter covers financial data visualization from quick exploratory plots to publication-quality 3D surfaces. You will use pandas' built-in plotting for rapid EDA, animate the U.S. Treasury yield curve with Matplotlib, plot options implied volatility surfaces, and build statistical relationship charts with Seaborn. These visualization skills are essential for understanding data before building trading signals.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `matplotlib` | Core plotting library used for line charts, bar plots, 3D surface plots, and animated yield curve visualizations |
| `seaborn` | Statistical visualization library for box plots, joint plots, and correlation heatmaps across Dow Jones stocks |
| `pandas` | Provides built-in `.plot()` methods for quick visualization of time series, histograms, scatter plots, and scatter matrices |
| `numpy` | Array operations for meshgrid construction, data reshaping, and frame indexing in animations |
| `openbb` | Downloads equity prices, Treasury rates, and options chain data used in visualizations |

## Recipes

1. **Quickly Visualizing Data Using pandas**
   [Notebook](./04a_quickly_visualizing_data_using_pandas.ipynb)
   Generate line charts, bar plots, histograms, box plots, scatter plots, scatter matrices, and bootstrap plots directly from pandas DataFrames for rapid exploratory analysis.

2. **Animating the Evolution of the Yield Curve with Matplotlib**
   [Notebook](./04b_animating_the_evolution_of_the_yield_curve_with_matplotlib.ipynb)
   Build an animated visualization of the U.S. Treasury yield curve from 1985 to present, highlighting periods of curve inversion that signal potential recessions.

3. **Plotting Options Implied Volatility Surfaces with Matplotlib**
   [Notebook](./04c_plotting_options_implied_volatility_surfaces_with_matplotlib.ipynb)
   Download a live options chain, filter and pivot the data, then render a 3D surface plot of implied volatility across strikes and days to expiration.

4. **Visualizing Statistical Relationships with Seaborn**
   [Notebook](./04d_visualizing_statistical_relationships_with_seaborn.ipynb)
   Create box plots of return distributions, joint regression plots for asset vs. benchmark, and a full correlation heatmap across Dow Jones Industrial Average stocks.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
