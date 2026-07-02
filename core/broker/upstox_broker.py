import os
import requests
from dotenv import load_dotenv

from core.broker.broker_base import BrokerBase

load_dotenv()


class UpstoxBroker(BrokerBase):
    def __init__(self):
        self.access_token = os.getenv("UPSTOX_ACCESS_TOKEN")
        self.mode = os.getenv("BROKER_MODE", "PAPER")

    def place_order(self, order: dict) -> dict:
        if self.mode != "LIVE":
            return {
                "status": "PAPER_MODE",
                "message": "Order not sent. BROKER_MODE is PAPER.",
                "order": order,
            }

        if not self.access_token:
            return {
                "status": "ERROR",
                "message": "UPSTOX_ACCESS_TOKEN missing.",
            }

        payload = {
            "quantity": int(order["quantity"]),
            "product": "D",
            "validity": "DAY",
            "price": 0,
            "tag": "AI_QUANT_PRO",
            "instrument_token": order["symbol"],
            "order_type": "MARKET",
            "transaction_type": "BUY",
            "disclosed_quantity": 0,
            "trigger_price": 0,
            "is_amo": False,
        }

        headers = {
            "Authorization": f"Bearer {self.access_token}",
            "Accept": "application/json",
            "Content-Type": "application/json",
        }

        url = "https://api.upstox.com/v2/order/place"

        response = requests.post(url, json=payload, headers=headers, timeout=10)

        return {
            "status_code": response.status_code,
            "response": response.json(),
            "payload": payload,
        }