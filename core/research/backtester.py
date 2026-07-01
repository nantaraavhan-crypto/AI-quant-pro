from core.risk.position_sizing import calculate_position_size


def run_backtest(
    df,
    capital=100000,
    risk_per_trade=0.01,
    stop_loss_pct=0.015,
    target_pct=0.03,
    brokerage_pct=0.001
):
    position = 0
    entry_price = 0
    stop_loss_price = 0
    target_price = 0
    trades = []
    cash = capital

    for i in range(len(df)):
        price = float(df["Close"].iloc[i])
        signal = int(df["Signal"].iloc[i])
        date = df.index[i]

        if signal == 1 and position == 0:
            entry_price = price
            stop_loss_price = entry_price * (1 - stop_loss_pct)
            target_price = entry_price * (1 + target_pct)

            quantity = calculate_position_size(
                cash,
                entry_price,
                stop_loss_price,
                risk_per_trade
            )

            quantity = min(quantity, int(cash // price))

            if quantity > 0:
                cost = quantity * price
                brokerage = cost * brokerage_pct
                cash -= cost + brokerage
                position = quantity

                trades.append({
                    "Date": date,
                    "Type": "BUY",
                    "Price": round(price, 2),
                    "Quantity": int(quantity),
                    "StopLoss": round(stop_loss_price, 2),
                    "Target": round(target_price, 2),
                    "Cash": round(cash, 2)
                })

        elif position > 0:
            exit_reason = None

            if price <= stop_loss_price:
                exit_reason = "STOP LOSS"
            elif price >= target_price:
                exit_reason = "TARGET"
            elif signal == -1:
                exit_reason = "SELL SIGNAL"

            if exit_reason:
                sell_value = position * price
                brokerage = sell_value * brokerage_pct
                cash += sell_value - brokerage

                profit = (price - entry_price) * position
                profit_after_cost = profit - brokerage

                trades.append({
                    "Date": date,
                    "Type": "SELL",
                    "Reason": exit_reason,
                    "Price": round(price, 2),
                    "Quantity": int(position),
                    "Profit": round(profit_after_cost, 2),
                    "Cash": round(cash, 2)
                })

                position = 0

    final_value = cash

    if position > 0:
        final_value += position * float(df["Close"].iloc[-1])

    return trades, round(final_value, 2), round(final_value - capital, 2)