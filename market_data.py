import yfinance as yf

def get_prices(ticker, period="1y"):
    data = yf.download(ticker, period=period, auto_adjust=True, progress=False)
    if data.empty:
        raise ValueError(f"No price data returned for {ticker}. Check the ticker.")
    if hasattr(data.columns, "levels"):
        data.columns = data.columns.get_level_values(0)
    data = data.reset_index()
    data.columns = [str(col).lower().replace(" ", "_") for col in data.columns]
    if "date" not in data.columns:
        data = data.rename(columns={data.columns[0]: "date"})
    return data
