from core.scanner.market_scanner import MarketScanner
from core.scanner.watchlists import NIFTY50
from core.scanner.report_generator import save_report

scanner = MarketScanner(NIFTY50)

results = scanner.scan()

save_report(results)

print("\n===============================")
print(" AI QUANT TERMINAL")
print("===============================\n")

for stock in results[:10]:

    print(

        f"{stock['Symbol']:18}"

        f" Score {stock['AI Score']:>3}"

        f" | Conf {stock['Confidence']:>2}%"

        f" | Risk {stock['Risk']:>3}"

        f" | Trend {stock['Trend']}"

    )

print("\nTop opportunities generated successfully.")