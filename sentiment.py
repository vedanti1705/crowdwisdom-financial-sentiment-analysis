import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

analyzer = SentimentIntensityAnalyzer()

def score_sentiment(df):
    result = df.copy()
    if result.empty:
        result["sentiment_score"] = pd.Series(dtype=float)
        result["sentiment_label"] = pd.Series(dtype=str)
        return result
    scores = result["text"].fillna("").apply(analyzer.polarity_scores)
    result["sentiment_score"] = scores.apply(lambda item: item["compound"])
    result["sentiment_label"] = result["sentiment_score"].apply(
        lambda value: "positive" if value >= 0.05 else ("negative" if value <= -0.05 else "neutral")
    )
    return result
