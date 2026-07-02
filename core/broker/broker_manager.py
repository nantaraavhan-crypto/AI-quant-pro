from core.broker.paper_broker import PaperBroker
from core.broker.angel_broker import AngelBroker
from core.broker.dhan_broker import DhanBroker
from core.broker.fyers_broker import FyersBroker
from core.broker.upstox_broker import UpstoxBroker


BROKERS = {
    "Paper": PaperBroker,
    "Angel One": AngelBroker,
    "DhanHQ": DhanBroker,
    "Fyers": FyersBroker,
    "Upstox": UpstoxBroker,
}


def get_broker(name: str):
    broker_class = BROKERS.get(name, PaperBroker)
    return broker_class()


def available_brokers():
    return list(BROKERS.keys())