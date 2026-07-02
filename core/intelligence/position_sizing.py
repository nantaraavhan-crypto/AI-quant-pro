def calculate_position_sizing(
    capital: float,
    entry_price: float,
    stop_loss: float,
    risk_percent: float = 1.0
) -> dict:
    risk_amount = capital * (risk_percent / 100)
    risk_per_share = entry_price - stop_loss

    if risk_per_share <= 0:
        return {
            "Suggested Quantity": 0,
            "Capital Required": 0,
            "Max Risk ₹": 0,
            "Risk %": risk_percent
        }

    quantity = int(risk_amount // risk_per_share)
    capital_required = quantity * entry_price

    if capital_required > capital:
        quantity = int(capital // entry_price)
        capital_required = quantity * entry_price

    return {
        "Suggested Quantity": quantity,
        "Capital Required": round(capital_required, 2),
        "Max Risk ₹": round(quantity * risk_per_share, 2),
        "Risk %": risk_percent
    }