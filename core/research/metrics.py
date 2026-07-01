def calculate_metrics(trades, initial_capital, final_value):
    sell_trades = [t for t in trades if t["Type"] == "SELL"]

    total_trades = len(sell_trades)
    winning_trades = [t for t in sell_trades if t["Profit"] > 0]
    losing_trades = [t for t in sell_trades if t["Profit"] < 0]

    win_rate = (len(winning_trades) / total_trades * 100) if total_trades else 0

    total_profit = sum(t["Profit"] for t in winning_trades)
    total_loss = abs(sum(t["Profit"] for t in losing_trades))

    profit_factor = (total_profit / total_loss) if total_loss > 0 else 0

    net_profit = final_value - initial_capital
    return_pct = (net_profit / initial_capital) * 100

    return {
        "Net Profit": round(net_profit, 2),
        "Return %": round(return_pct, 2),
        "Total Closed Trades": total_trades,
        "Winning Trades": len(winning_trades),
        "Losing Trades": len(losing_trades),
        "Win Rate %": round(win_rate, 2),
        "Profit Factor": round(profit_factor, 2)
    }