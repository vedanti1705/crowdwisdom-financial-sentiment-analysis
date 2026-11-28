import streamlit as st
import plotly.express as px
from config.settings import PROCESSED_DIR
from src.data_collection import collect_live_data, demo_data
from src.preprocessing import normalize_records
from src.sentiment import score_sentiment
from src.market_data import get_prices
from src.features import build_features
from src.model import train_model, estimate_direction

st.set_page_config(page_title="Financial Sentiment Monitor", page_icon="📊", layout="wide")
st.title("Financial Sentiment & Price Movement Monitor")
st.caption("CrowdWisdomTrading internship assessment prototype | Educational use only")

with st.sidebar:
    st.header("Analysis settings")
    ticker = st.text_input("Asset ticker", "AAPL").strip().upper()
    period = st.selectbox("Historical period", ["6mo", "1y", "2y", "5y"], index=1)
    source = st.radio("Text source", ["Demo sample", "Apify Actor"])
    run = st.button("Run analysis", type="primary")

if run:
    try:
        with st.spinner("Collecting and processing data..."):
            raw = demo_data() if source == "Demo sample" else collect_live_data()
            sentiment = score_sentiment(normalize_records(raw))
            prices = get_prices(ticker, period)
            dataset = build_features(sentiment, prices)
            PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
            sentiment.to_csv(PROCESSED_DIR / "sentiment_results.csv", index=False)
            prices.to_csv(PROCESSED_DIR / "market_prices.csv", index=False)
            dataset.to_csv(PROCESSED_DIR / "model_dataset.csv", index=False)

        if source == "Demo sample":
            st.info("Demo data is illustrative sample text, not live scraped content.")
        st.success(f"Pipeline completed for {ticker}.")
        col1, col2, col3 = st.columns(3)
        col1.metric("Text records", len(sentiment))
        col2.metric("Mean sentiment", f"{sentiment.sentiment_score.mean():.3f}" if len(sentiment) else "N/A")
        positive = int((sentiment.sentiment_label == "positive").sum()) if len(sentiment) else 0
        col3.metric("Positive records", positive)

        if len(sentiment):
            left, right = st.columns(2)
            counts = sentiment.sentiment_label.value_counts().rename_axis("sentiment").reset_index(name="count")
            left.plotly_chart(px.pie(counts, names="sentiment", values="count", title="Sentiment distribution"), use_container_width=True)
            right.plotly_chart(px.histogram(sentiment, x="sentiment_score", nbins=15, title="Sentiment score distribution"), use_container_width=True)
            st.subheader("Text records")
            st.dataframe(sentiment[["created_at", "source", "sentiment_label", "sentiment_score", "text"]], use_container_width=True)

        st.subheader(f"{ticker} historical price")
        st.plotly_chart(px.line(prices, x="date", y="close", title=f"{ticker} adjusted closing price"), use_container_width=True)
        try:
            model, metrics = train_model(dataset)
            forecast = estimate_direction(model, dataset)
            a, b, c = st.columns(3)
            a.metric("Chronological test accuracy", f"{metrics['accuracy']:.1%}")
            b.metric("Experimental direction", forecast["direction"])
            c.metric("Estimated probability UP", f"{forecast['probability_up']:.1%}")
            st.caption(f"Evaluation held out {metrics['test_rows']} daily rows. Small test sets can be unstable.")
            with st.expander("Classification report"):
                st.text(metrics["report"])
        except ValueError as error:
            st.warning(f"Model evaluation skipped: {error}")

        st.download_button("Download sentiment CSV", sentiment.to_csv(index=False), "sentiment_results.csv", "text/csv")
    except Exception as error:
        st.error(f"Pipeline failed: {error}")
        st.caption("Check your ticker, internet connection, Apify credentials, and Actor input JSON.")
else:
    st.info("Choose a ticker and text source, then click Run analysis.")
    st.markdown("**Getting started**")
    st.markdown("""
1. Install packages from requirements.txt.
2. Copy `.env.example` to `.env` and configure your Apify Actor.
3. Start with **Demo sample** to check the dashboard.
""")
