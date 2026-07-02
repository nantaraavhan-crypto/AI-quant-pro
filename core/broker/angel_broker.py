class AngelBroker:
    name = "Angel One SmartAPI"

    def get_status(self):
        return {
            "broker": self.name,
            "connected": False,
            "mode": "NOT_CONNECTED",
            "message": "Angel One integration placeholder. Add API credentials later."
        }

    def place_order(self, order: dict):
        return {
            "status": "NOT_CONNECTED",
            "broker": self.name,
            "message": "Angel One broker is not connected yet.",
            "order": order
        }