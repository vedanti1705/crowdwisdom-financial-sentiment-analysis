import pandas as pd
from config.settings import RAW_DIR
from src.apify_client import fetch_records

def collect_live_data():
    rows = fetch_records()
    df = pd.DataFrame(rows)
    df.to_json(RAW_DIR / "apify_records.json", orient="records", indent=2, date_format="iso")
    return df

def demo_data():
    rows = [
        ("Investors are watching the quarterly results closely.", "2026-11-20", "demo-news", ""),
        ("Strong product demand could support revenue growth.", "2026-11-20", "demo-social", ""),
        ("Rising costs may put pressure on margins.", "2026-11-21", "demo-news", ""),
        ("I am cautious until management gives clearer guidance.", "2026-11-21", "demo-social", ""),
        ("The company announced a new partnership today.", "2026-11-22", "demo-news", ""),
        ("Market volatility makes short-term direction uncertain.", "2026-11-22", "demo-social", ""),
    ]
    return pd.DataFrame(rows, columns=["text", "created_at", "source", "url"])
