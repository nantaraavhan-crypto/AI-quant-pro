from core.data.historical_data import get_historical_data
from core.features.feature_factory import add_features
from core.features.regime import add_market_regime
from core.strategies.ema_rsi_strategy import generate_signals
from core.research.backtester import run_backtest
from core.research.metrics import calculate_metrics


def run_multi_stock_test(
    symbols: list[str],
    capital: float = 100000
) -> list[dict]:
    results = []

    for symbol in symbols:
        try:
            df = get_historical_data(symbol)
            df = add_features(df)
            df = add_market_regime(df)
            df = generate_signals(df)

            trades, final_value, total_profit = run_backtest(
                df,
                capital=capital
            )

            metrics = calculate_metrics(trades, capital, final_value)

            results.append({
                "Symbol": symbol,
                "Final Value": final_value,
                "Profit/Loss": total_profit,
                "Return %": metrics["Return %"],
                "Win Rate %": metrics["Win Rate %"],
                "Profit Factor": metrics["Profit Factor"],
                "Trades": metrics["Total Closed Trades"]
            })

        except Exception as e:
            results.append({
                "Symbol": symbol,
                "Error": str(e)
            })

    return results