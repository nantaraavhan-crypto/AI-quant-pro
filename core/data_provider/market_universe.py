from core.scanner.watchlists import ALL_WATCHLISTS


def get_universe(name: str):
    return ALL_WATCHLISTS.get(name, ALL_WATCHLISTS["Nifty 50"])


def get_all_universe_names():
    return list(ALL_WATCHLISTS.keys())