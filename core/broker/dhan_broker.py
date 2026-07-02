class DhanBroker:
    name = "DhanHQ"

    def get_status(self):
        return {
            "broker": self.name,
            "connected": False,
            "mode": "NOT_CONNECTED",
            "message": "DhanHQ integration placeholder. Add API credentials later."
        }

    def place_order(self, order: dict):
        return {
            "status": "NOT_CONNECTED",
            "broker": self.name,
            "message": "DhanHQ broker is not connected yet.",
            "order": order
        }