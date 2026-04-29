# 🏢 Real Estate Deal Analyzer

An AI-powered Streamlit application for evaluating real estate investment opportunities. Built for real estate firms that need fast, data-driven acquisition decisions.

## What It Does

- Calculates all key investment metrics: Cap Rate, Cash-on-Cash Return, NOI, GRM, DSCR, Break-Even Ratio
- Projects 10-year cash flows with rent growth and expense inflation modeling
- Uses **Google Gemini AI** to score each deal 1–10 and deliver a plain-English Acquire / Negotiate / Pass verdict
- Exports full analysis to JSON for record-keeping

## Demo

![Demo Screenshot](https://via.placeholder.com/800x450?text=Real+Estate+Deal+Analyzer+Demo)

## Quick Start

**1. Clone the repo**
```bash
git clone https://github.com/YOUR_USERNAME/real-estate-deal-analyzer.git
cd real-estate-deal-analyzer
```

**2. Install dependencies**
```bash
pip install -r requirements.txt
```

**3. Set up your API key**
```bash
cp .env.example .env
# Edit .env and add your Anthropic API key
```

**4. Run the app**
```bash
streamlit run app.py
```

Then open [http://localhost:8501](http://localhost:8501) in your browser.

## Get Your API Key

Go to [aistudio.google.com](https://aistudio.google.com), sign in with your Google account, click **Get API Key** → **Create API Key**. It's completely free. Paste it in your `.env` file.

## Metrics Explained

| Metric | Formula | Good Threshold |
|--------|---------|---------------|
| Cap Rate | NOI / Purchase Price | ≥ 6% |
| Cash-on-Cash | Annual Cash Flow / Down Payment | ≥ 8% |
| GRM | Purchase Price / Gross Annual Rent | ≤ 12x |
| DSCR | NOI / Annual Debt Service | ≥ 1.25 |
| Break-Even Ratio | (Debt + Expenses) / EGI | ≤ 80% |

## Tech Stack

- **Frontend:** Streamlit
- **Charts:** Plotly
- **AI:** Google Gemini API (free tier)
- **Language:** Python 3.10+

## Project Structure

```
real-estate-deal-analyzer/
├── app.py           # Streamlit UI
├── analyzer.py      # Financial logic + Claude integration
├── requirements.txt
├── .env.example     # API key template
└── README.md
```

## License

MIT
