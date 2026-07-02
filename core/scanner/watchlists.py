NIFTY50 = [
    "RELIANCE.NS", "TCS.NS", "HDFCBANK.NS", "ICICIBANK.NS", "INFY.NS",
    "SBIN.NS", "LT.NS", "AXISBANK.NS", "ITC.NS", "BAJFINANCE.NS",
    "BHARTIARTL.NS", "HINDUNILVR.NS", "MARUTI.NS", "ULTRACEMCO.NS",
    "KOTAKBANK.NS", "TITAN.NS", "NTPC.NS", "POWERGRID.NS", "ONGC.NS", "BEL.NS"
]

BANKING = [
    "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS", "AXISBANK.NS",
    "KOTAKBANK.NS", "BANKBARODA.NS", "PNB.NS", "FEDERALBNK.NS"
]

IT = [
    "TCS.NS", "INFY.NS", "WIPRO.NS", "HCLTECH.NS", "TECHM.NS", "LTIM.NS"
]

AUTO = [
    "MARUTI.NS", "TATAMOTORS.NS", "M&M.NS", "BAJAJ-AUTO.NS",
    "HEROMOTOCO.NS", "EICHERMOT.NS"
]

COMMODITIES = [
    "GC=F",      # Gold futures
    "SI=F",      # Silver futures
    "CL=F",      # Crude oil futures
    "BZ=F",      # Brent crude
    "NG=F",      # Natural gas
    "HG=F"       # Copper
]

GLOBAL_INDICES = [
    "^NSEI",     # Nifty 50
    "^NSEBANK", # Bank Nifty
    "^GSPC",    # S&P 500
    "^IXIC",    # Nasdaq
    "^DJI",     # Dow Jones
    "^FTSE",    # FTSE 100
    "^N225"     # Nikkei
]

CRYPTO = [
    "BTC-USD",
    "ETH-USD",
    "SOL-USD",
    "BNB-USD"
]

ALL_WATCHLISTS = {
    "Nifty 50": NIFTY50,
    "Banking": BANKING,
    "IT": IT,
    "Auto": AUTO,
    "Commodities": COMMODITIES,
    "Global Indices": GLOBAL_INDICES,
    "Crypto": CRYPTO,
}