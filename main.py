from core.research.multi_stock_runner import run_multi_stock_test
from core.portfolio.ranking import rank_stocks

symbols = [
    "RELIANCE.NS",
    "TCS.NS",
    "INFY.NS",
    "HDFCBANK.NS",
    "ICICIBANK.NS",
    "SBIN.NS",
    "AXISBANK.NS",
    "LT.NS",
    "ITC.NS",
    "BAJFINANCE.NS"
]

results = run_multi_stock_test(symbols)
ranked = rank_stocks(results)

print("\n========== RAW RESULTS ==========")
for r in results:
    print(r)

print("\n========== AI QUANT V2 STOCK RANKING ==========")

if not ranked:
    print("No ranked results found. Check RAW RESULTS above for errors.")

for stock in ranked:
    print(
        f"{stock['Symbol']} | "
        f"Return: {stock['Return %']}% | "
        f"PF: {stock['Profit Factor']} | "
        f"Win Rate: {stock['Win Rate %']}% | "
        f"Score: {stock['Score']} | "
        f"Decision: {stock['Decision']}"
    )