# Financial Sentiment & Price Movement Pipeline

A Python prototype that collects public text through Apify, scores text sentiment, downloads historical prices, and displays results in Streamlit.

**Educational prototype only.** It is not investment advice and its experimental direction estimate must not be used for real-money trading.

## Features
- Apify Actor integration (Actor input is configurable).
- Text normalization and duplicate removal.
- Positive / neutral / negative sentiment scoring with VADER.
- Historical price data through yfinance.
- A baseline Random Forest classifier with chronological evaluation.
- Streamlit dashboard with Plotly charts and CSV export.

## Setup (Windows)
```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Copy `.env.example` to `.env`. Add your Apify token, Actor ID, and the input JSON required by that Actor. The second service mentioned in the assignment was not visible in the brief provided here, so no unknown service has been guessed.

Run:
```bash
streamlit run app.py
```
Or:
```bash
python scripts/run_pipeline.py --ticker AAPL --period 1y
```
Use `--demo` to run with illustrative sample text without Apify:
```bash
python scripts/run_pipeline.py --ticker AAPL --demo
```

## Important notes
- Apify Actor input fields differ. Copy the exact JSON schema/input from the Actor you select.
- Demo text is illustrative, not live scraped data.
- VADER is general-purpose and not finance-specific.
- Social posts can be noisy, duplicated, promotional, or manipulated.
- The model uses lagged returns and daily sentiment features. A chronological split is used to reduce look-ahead leakage, but this is not proof of predictive value.
- Never commit `.env` or API tokens to GitHub.

## Suggested submission checks
1. Configure and run your chosen Apify Actor.
2. Verify the raw records and normalized output.
3. Run the dashboard and save screenshots of your actual results.
4. Update this README with the exact Actor, sources, and tests you performed.
5. Push the project to your own GitHub repository.
