def calculate_position_size(
    capital: float,
    entry_price: float,
    stop_loss_price: float,
    risk_per_trade: float = 0.01
) -> int:
    risk_amount = capital * risk_per_trade
    risk_per_share = entry_price - stop_loss_price

    if risk_per_share <= 0:
        return 0

    return int(risk_amount // risk_per_share)