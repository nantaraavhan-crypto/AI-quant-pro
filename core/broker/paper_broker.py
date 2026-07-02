class PaperBroker:
    name = "Paper Broker"

    def get_status(self):
        return {
            "broker": self.name,
            "connected": True,
            "mode": "PAPER",
            "message": "Paper broker is active. No real orders will be placed."
        }

    def place_order(self, order: dict):
        return {
            "status": "PAPER_ORDER_CREATED",
            "broker": self.name,
            "order": order
        }