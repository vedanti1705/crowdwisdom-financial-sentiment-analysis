import pandas as pd

def build_features(sentiment, prices):
    market = prices.copy()
    market["date"] = pd.to_datetime(market["date"], utc=True).dt.date
    market["daily_return"] = market["close"].pct_change()
    market["next_return"] = market["daily_return"].shift(-1)
    market["target_up"] = (market["next_return"] > 0).astype(int)

    if sentiment.empty or sentiment["created_at"].isna().all():
        daily = pd.DataFrame(columns=["date", "sentiment_mean", "sentiment_count", "positive_share", "negative_share"])
    else:
        posts = sentiment.dropna(subset=["created_at"]).copy()
        posts["date"] = pd.to_datetime(posts["created_at"], utc=True).dt.date
        daily = posts.groupby("date").agg(
            sentiment_mean=("sentiment_score", "mean"),
            sentiment_count=("sentiment_score", "size"),
            positive_share=("sentiment_label", lambda values: (values == "positive").mean()),
            negative_share=("sentiment_label", lambda values: (values == "negative").mean()),
        ).reset_index()

    merged = market.merge(daily, on="date", how="left")
    for column in ("sentiment_mean", "sentiment_count", "positive_share", "negative_share"):
        merged[column] = merged[column].fillna(0)
    merged["return_lag1"] = merged["daily_return"].shift(1)
    merged["return_lag2"] = merged["daily_return"].shift(2)
    merged["sentiment_lag1"] = merged["sentiment_mean"].shift(1)
    return merged.dropna(subset=["return_lag1", "return_lag2", "next_return"]).reset_index(drop=True)
