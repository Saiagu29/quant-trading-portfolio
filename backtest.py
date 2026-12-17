
from pathlib import Path

import pandas as pd
import yfinance as yf
import vectorbt as vbt
import matplotlib.pyplot as plt


# Project configuration
TICKER = "AAPL"
START_DATE = "2020-01-01"
END_DATE = "2025-01-01"
INITIAL_CAPITAL = 10000

RESULTS_DIR = Path(__file__).resolve().parent / "results"
RESULTS_DIR.mkdir(exist_ok=True)

# Download historical market data
data = yf.download(
    TICKER,
    start=START_DATE,
    end=END_DATE,
    auto_adjust=True,
    progress=False
)

if data.empty:
    raise ValueError("No historical market data retrieved.")

close = data["Close"]

if isinstance(close, pd.DataFrame):
    close = close.iloc[:, 0]

close = close.dropna().sort_index()
close = close[~close.index.duplicated()]

print(f"Stock: {TICKER}")
print(f"Trading days: {len(close)}")

# Calculate moving averages
fast_ma = vbt.MA.run(close, window=20)
slow_ma = vbt.MA.run(close, window=50)

# Generate signals and execute on the following trading day
entries = fast_ma.ma_crossed_above(slow_ma).shift(
    1, fill_value=False
)
exits = fast_ma.ma_crossed_below(slow_ma).shift(
    1, fill_value=False
)

# Backtest the strategy
portfolio = vbt.Portfolio.from_signals(
    close,
    entries,
    exits,
    init_cash=INITIAL_CAPITAL,
    fees=0.001,
    slippage=0.001,
    freq="1D"
)

# Generate performance results
stats = portfolio.stats()

print("\nStrategy Performance")
print(stats.to_string())

stats.to_csv(RESULTS_DIR / "performance_metrics.csv")

# Plot stock prices and moving averages
fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(close, label="AAPL Closing Price", alpha=0.7)
ax.plot(fast_ma.ma, label="20-Day Moving Average")
ax.plot(slow_ma.ma, label="50-Day Moving Average")

ax.scatter(
    close.index[entries],
    close[entries],
    marker="^",
    color="green",
    label="Buy Signal"
)

ax.scatter(
    close.index[exits],
    close[exits],
    marker="v",
    color="red",
    label="Sell Signal"
)

ax.set_title("AAPL Moving Average Crossover Strategy")
ax.set_xlabel("Date")
ax.set_ylabel("Price (USD)")
ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(RESULTS_DIR / "strategy_signals.png", dpi=150)
plt.close(fig)

# Compare strategy performance with buy and hold
strategy_value = portfolio.value()
benchmark_value = close / close.iloc[0] * INITIAL_CAPITAL

fig, ax = plt.subplots(figsize=(12, 6))

ax.plot(strategy_value, label="Moving Average Strategy")
ax.plot(benchmark_value, label="Buy and Hold")

ax.set_title("Strategy vs Buy and Hold")
ax.set_xlabel("Date")
ax.set_ylabel("Portfolio Value (USD)")
ax.legend()
ax.grid(alpha=0.3)

fig.tight_layout()
fig.savefig(RESULTS_DIR / "portfolio_performance.png", dpi=150)
plt.close(fig)

print(f"\nResults saved to: {RESULTS_DIR}")
