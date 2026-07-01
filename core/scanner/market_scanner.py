from datetime import datetime

from core.data.historical_data import get_historical_data
from core.features.feature_factory import add_features
from core.features.regime import add_market_regime
from core.scanner.scoring_engine import calculate_ai_score


class MarketScanner:

    def __init__(self, watchlist):
        self.watchlist = watchlist

    def scan(self):

        results = []

        print(f"\nScanning {len(self.watchlist)} stocks...\n")

        for symbol in self.watchlist:

            try:

                df = get_historical_data(symbol)

                if df.empty:
                    continue

                df = add_features(df)
                df = add_market_regime(df)

                ai = calculate_ai_score(df)

                latest = df.iloc[-1]

                results.append({

                    "Symbol": symbol,

                    "Price": round(float(latest["Close"]), 2),

                    "AI Score": ai.score,

                    "Confidence": ai.confidence,

                    "Expected Return %": ai.expected_return,

                    "Risk": ai.risk,

                    "Trend": "Bullish" if latest["EMA50"] > latest["EMA200"] else "Bearish",

                    "Regime": "Trending" if latest["TRENDING_MARKET"] else "Sideways",

                    "Reasons": ", ".join(ai.reasons)

                })

            except Exception as e:

                print(symbol, e)

        results = sorted(

            results,

            key=lambda x: x["AI Score"],

            reverse=True

        )

        return results