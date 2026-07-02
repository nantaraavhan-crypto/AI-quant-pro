from core.data.historical_data import get_historical_data
from core.features.v2.feature_engine import build_features

from core.scanner.scoring_engine import calculate_ai_score
from core.scanner.trade_plan import create_trade_plan
from core.scanner.ranking_engine import calculate_final_rank, get_trade_quality

from core.models.ml_predictor import predict_probability

from core.intelligence.master_score import calculate_master_score
from core.intelligence.fundamental_score import calculate_fundamental_score
from core.intelligence.news_score import calculate_news_score
from core.intelligence.volume_score import calculate_volume_score
from core.intelligence.position_sizing import calculate_position_sizing


class MarketScanner:
    def __init__(self, watchlist, capital=100000, risk_percent=1.0):
        self.watchlist = watchlist
        self.capital = capital
        self.risk_percent = risk_percent

    def scan(self):
        results = []

        print(f"\nScanning {len(self.watchlist)} assets...\n")

        for symbol in self.watchlist:
            try:
                df = get_historical_data(symbol)

                if df.empty:
                    continue

                df = build_features(df)

                if df.empty:
                    continue

                latest = df.iloc[-1]

                ai = calculate_ai_score(df)
                probability = predict_probability(df)

                trade_plan = create_trade_plan(
                    price=float(latest["Close"]),
                    atr=float(latest["ATR"]),
                    ai_score=ai.score,
                    confidence=ai.confidence,
                )

                blended_score = round((ai.score * 0.60) + (probability * 0.40), 2)

                fundamental = calculate_fundamental_score(symbol)
                news = calculate_news_score(symbol)
                volume = calculate_volume_score(latest)

                position = calculate_position_sizing(
                    capital=self.capital,
                    entry_price=float(trade_plan["Entry High"]),
                    stop_loss=float(trade_plan["Stop Loss"]),
                    risk_percent=self.risk_percent,
                )

                row = {
                    "Symbol": symbol,
                    "Price": round(float(latest["Close"]), 2),

                    "Recommendation": trade_plan["Recommendation"],
                    "Final Rank": 0,
                    "Trade Quality": "N/A",

                    "AI Score": blended_score,
                    "Raw AI Score": ai.score,
                    "ML Probability %": probability,
                    "Confidence": ai.confidence,
                    "Expected Return %": ai.expected_return,
                    "Risk": ai.risk,

                    "Trend": "Bullish" if latest["EMA50"] > latest["EMA200"] else "Bearish",
                    "Regime": "Trending" if latest["ADX"] > 20 else "Sideways",

                    "Entry Low": trade_plan["Entry Low"],
                    "Entry High": trade_plan["Entry High"],
                    "Stop Loss": trade_plan["Stop Loss"],
                    "Target 1": trade_plan["Target 1"],
                    "Target 2": trade_plan["Target 2"],
                    "Risk/Reward": trade_plan["Risk/Reward"],

                    **fundamental,
                    **news,
                    **volume,
                    **position,

                    "Reasons": ", ".join(ai.reasons),
                }

                row["Final Rank"] = calculate_final_rank(row)
                row["Trade Quality"] = get_trade_quality(row["Final Rank"])

                master = calculate_master_score(row)
                row.update(master)

                results.append(row)

            except Exception as e:
                print(f"{symbol}: {e}")

        return sorted(results, key=lambda x: x["Master Score"], reverse=True)