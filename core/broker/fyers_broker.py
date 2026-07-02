class FyersBroker:
    name = "Fyers"

    def get_status(self):
        return {
            "broker": self.name,
            "connected": False,
            "mode": "NOT_CONNECTED",
            "message": "Fyers integration placeholder. Add API credentials later."
        }

    def place_order(self, order: dict):
        return {
            "status": "NOT_CONNECTED",
            "broker": self.name,
            "message": "Fyers broker is not connected yet.",
            "order": order
        }