# Chapter 7. Build Alpha Factors for Stock Portfolios

## Overview

This chapter covers the core workflow for building and analyzing alpha factors. You will decompose stock returns using PCA to identify latent drivers, estimate and hedge portfolio beta with linear regression, measure portfolio sensitivity to the Fama-French size and value factors, test whether volatility predicts future returns, and build a cross-sectional factor ranking model using Zipline's Pipeline API. These techniques form the foundation for systematic portfolio construction.

## Python Libraries

| Library | Role in This Chapter |
|---------|---------------------|
| `scikit-learn` | Provides the PCA implementation for dimensionality reduction of stock return data |
| `statsmodels` | OLS regression and rolling OLS for estimating factor betas and time-varying sensitivities |
| `scipy` | Spearman rank correlation for testing statistical relationships between volatility and forward returns |
| `pandas_datareader` | Downloads Fama-French factor data for multi-factor regression analysis |
| `zipline` | Pipeline API for building cross-sectional factor ranking models with custom factors and liquidity filters |
| `matplotlib` | Visualization of PCA variance, factor exposures, regression lines, and rolling risk contributions |
| `seaborn` | Joint plots for visualizing volatility-return relationships |
| `numpy` | Matrix operations for PCA projection, regression solving, and factor covariance calculations |
| `pandas` | Data manipulation for returns, factor merging, rolling calculations, and MultiIndex operations |
| `openbb` | Downloads historical price data for portfolio stocks |

## Recipes

1. **Identifying Latent Return Drivers Using Principal Component Analysis**
   [Notebook](./05a_identifying_latent_return_drivers_using_principal_component_analysis.ipynb)
   Apply PCA to a portfolio of stocks to extract the dominant return factors, visualize explained variance, and map each stock's exposure to the latent drivers.

2. **Finding and Hedging Portfolio Beta Using Linear Regression**
   [Notebook](./05b_finding_and_hedging_portfolio_beta_using_linear_regression.ipynb)
   Estimate portfolio beta relative to SPY using OLS regression, construct a beta-hedged portfolio, and compare information ratios before and after hedging.

3. **Analyzing Portfolio Sensitivities to the Fama-French Factors**
   [Notebook](./05c_analyzing_portfolio_sensitivities_to_the_fama-french_factors.ipynb)
   Measure portfolio exposure to SMB and HML using regression, compute rolling factor betas, and decompose active risk into factor-attributable and unexplained components.

4. **Assessing Market Inefficiency Based on Volatility**
   [Notebook](./05d_assessing_market_inefficiency_based_on_volatility.ipynb)
   Compute Parkinson volatility as a potential alpha factor, create lagged and forward return features at multiple horizons, and test predictive power using Spearman rank correlation.

5. **Preparing a Factor Ranking Model Using Zipline Pipelines**
   [Notebook](./05e_preparing_a_factor_ranking_model_using_zipline_pipelines.ipynb)
   Define a custom momentum factor in Zipline's Pipeline API, apply a dollar volume liquidity filter, and generate daily cross-sectional factor rankings across a universe of stocks.

---

**Jason Strimpel** has spent 20+ years inside real trading environments building, trading, and managing risk across the U.S., Europe, and Asia.
He started on a Chicago hedge fund desk, went on to become a **Risk Manager at JPMorgan**, and later worked as a **derivatives trader and risk quant**. In London, he led **production risk technology** for an energy derivatives firm. In Singapore, he stepped into executive leadership as **APAC CIO**, and built the **data science function for a global metals trading firm**.
Jason runs **[PyQuant News](https://www.pyquantnews.com/)** — a publication focused on **practical, real-world algorithmic trading with Python**.
Today, he shares the exact frameworks, tooling, and workflows used in professional environments through:
- The **[PyQuant Newsletter](https://substack.com/@pyquantnews)**
- His course, **[Getting Started With Python for Quant Finance](https://www.pyquantnews.com/getting-started-with-python-for-quant-finance)** *(1,700+ students)*
