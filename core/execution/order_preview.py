def build_order_preview(row: dict, quantity: int | None = None) -> dict:
    qty = quantity or int(row.get("Suggested Quantity", 0))

    return {
        "symbol": row.get("Symbol"),
        "action": "BUY",
        "quantity": qty,
        "entry_price": row.get("Entry High"),
        "stop_loss": row.get("Stop Loss"),
        "target_1": row.get("Target 1"),
        "target_2": row.get("Target 2"),
        "max_risk": row.get("Max Risk ₹"),
        "capital_required": row.get("Capital Required"),
        "reason": row.get("Reasons"),
        "mode": "MANUAL_CONFIRM_REQUIRED",
    }