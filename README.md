# Sector Regression Analysis (Financial Econometrics)

## Objective
To analyze the relationship between sector returns and market returns using regression.

## Data
- Source: Yahoo Finance (yfinance)
- Period: Oct 2025 – Apr 2026

## Methodology
- Computed daily returns
- Performed linear regression:
 Sector Return = α + β × Market Return

## Key Findings
- Banking sector shows highest sensitivity to market (high coefficient)
- FMCG shows moderate dependence
- IT shows lower dependence on market movements
- Banking sector exhibits highest systematic risk (beta > 1)

## Tools Used
- Python (pandas, statsmodels, yfinance)

## Files
- sector_analysis.py
- regression_interpretation.txt
- final_regression_summary.txt
