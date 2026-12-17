# Quantitative Trading Strategy Backtesting

## Project Overview

An independent learning project exploring quantitative trading and financial market analytics using VectorBT and Python. The project evaluates a moving-average crossover strategy against a buy-and-hold benchmark using historical Apple (AAPL) stock data.

## Tools and Libraries

- VectorBT – Strategy backtesting and performance analysis
- Python – Strategy implementation
- Pandas – Financial data processing
- Yahoo Finance – Historical market data
- Matplotlib – Financial data visualisation

## Strategy Configuration

| Parameter | Value |
|---|---|
| Stock | AAPL |
| Historical period | January 2020 – December 2024 |
| Initial simulated capital | $10,000 |
| Fast moving average | 20 trading days |
| Slow moving average | 50 trading days |
| Transaction fee | 0.1% |
| Slippage | 0.1% |

A buy signal is generated when the 20-day moving average crosses above the 50-day moving average. A sell signal is generated when it crosses below. Signals are shifted by one trading day to avoid executing using the same closing price that generated the signal.

## Backtesting Results

| Metric | Result |
|---|---:|
| Trading days analysed | 1,258 |
| Final portfolio value | $23,510.77 |
| Strategy return | 135.11% |
| Buy-and-hold return | 244.00% |
| Maximum drawdown | 24.84% |
| Total trades | 14 |
| Closed trade win rate | 61.54% |
| Sharpe ratio | 1.108 |
| Profit factor | 4.145 |

## Strategy Signals

![Moving Average Strategy](results/strategy_signals.png)

## Portfolio Performance

![Portfolio Performance](results/portfolio_performance.png)

## Key Findings

The moving-average strategy generated a positive historical return but underperformed the buy-and-hold benchmark. The strategy remained in cash during several periods, limiting participation in some upward market movements.

Transaction costs, market exposure and drawdown are important considerations when evaluating strategy performance beyond total returns.

## Limitations

- The analysis covers a single stock and historical period.
- The benchmark excludes transaction costs.
- Annualised risk metrics depend on VectorBT's frequency assumptions.
- Historical performance does not guarantee future results.
- All trades and capital are simulated.

## Running the Project

Create and activate a Python virtual environment, install the dependencies from requirements.txt and execute backtest.py.

The generated charts and performance metrics are saved in the results directory.

This project was completed as an independent learning exercise with AI-assisted development. It does not involve live trading or investment recommendations.