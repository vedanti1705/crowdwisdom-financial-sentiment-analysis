import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from config.settings import PROCESSED_DIR
from src.data_collection import collect_live_data, demo_data
from src.preprocessing import normalize_records
from src.sentiment import score_sentiment
from src.market_data import get_prices
from src.features import build_features
from src.model import train_model, estimate_direction

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ticker", default="AAPL")
    parser.add_argument("--period", default="1y")
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()

    raw = demo_data() if args.demo else collect_live_data()
    sentiment = score_sentiment(normalize_records(raw))
    prices = get_prices(args.ticker, args.period)
    dataset = build_features(sentiment, prices)
    sentiment.to_csv(PROCESSED_DIR / "sentiment_results.csv", index=False)
    prices.to_csv(PROCESSED_DIR / "market_prices.csv", index=False)
    dataset.to_csv(PROCESSED_DIR / "model_dataset.csv", index=False)

    model, metrics = train_model(dataset)
    forecast = estimate_direction(model, dataset)
    print(f"Chronological test accuracy: {metrics['accuracy']:.3f} ({metrics['test_rows']} rows)")
    print(f"Experimental next-session direction: {forecast['direction']}")
    print(f"Estimated probability of UP: {forecast['probability_up']:.3f}")
    print("Educational output only; not investment advice.")

if __name__ == "__main__":
    main()
