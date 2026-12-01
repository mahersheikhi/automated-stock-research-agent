# Automated Stock Research Agent

An automated Python research agent that searches a user-configured universe of
stocks and ETFs, evaluates market data and news, and supports optional Telegram research reports.

It combines Yahoo Finance data through yfinance, technical indicators, fundamental
and risk signals, and Google News RSS headline sentiment. Reports include ranked
candidates and recent-pullback recovery ideas with review horizons and price levels.

## Features

- Stock and ETF analysis with RSI, MACD, moving averages, ATR, and support/resistance.
- Explainable scores and headline sentiment.
- Up to five recovery candidates from the symbols you configure.
- Optional local Telegram reporting; manual public CI tests.
- General market reports with no personal portfolio loaded by the public workflow.
- CLI, Streamlit dashboard, and mocked notification tests.

## Demo — offline technical analysis

![Offline technical analysis demo using synthetic data](assets/offline-demo.svg)

Run the reproducible standalone demo without credentials, dependencies or network access:

```bash
python demos/demo.py
```

Example output (deterministic fictional prices):

```json
{
  "data": "synthetic",
  "symbol": "DEMO",
  "price": 124.2,
  "sma20": 119.8,
  "sma50": 113.8,
  "trend": "positive",
  "illustrative_stop": 120.47,
  "illustrative_target": 131.65,
  "reward_risk": 2,
  "notice": "Illustrative calculation, not a validated trading signal."
}
```

The chart is a static illustration of the same synthetic price series. This demo demonstrates moving averages and reward/risk arithmetic, not the full production pipeline or a validated buy/sell signal. No personal portfolio is used.

For live research, launch the Streamlit dashboard using the setup instructions below. Optional Telegram reports group Buy, Watch/Hold and Sell research signals; scheduled delivery is disabled in this public repository.

## Setup

Python 3.12 is recommended. From the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
```

For optional local Telegram delivery, set `TELEGRAM_BOT_TOKEN` and `TELEGRAM_CHAT_ID` in your local `.env`.
Never commit credentials or personal investment information.

No watchlist is supplied. Add your chosen symbols to `data/market_universe.csv`
using the columns `symbol,asset_type,enabled,exchange`. Asset types are `STOCK`
or `ETF`; set `enabled` to `true` for symbols to scan. This file becomes public
if committed. Use a private repository for confidential symbol selections.

```powershell
python main.py analyze SYMBOL
python main.py monitor --universe --daily-report --rebound-top 5
python -m streamlit run dashboard/streamlit_app.py
python -m pytest -q
```

## Public demo and automation

Run `python demos/demo.py` for a deterministic, offline illustration of trend and risk calculations using fictional prices. See [demo instructions](demos/README.md).

The public market-monitor workflow is manual and runs tests only. Scheduled Telegram delivery is disabled by default. Local Telegram integration is optional; keep credentials and personal operations private.

## Personal portfolio privacy

The public workflow does not restore or load personal portfolio configuration.
Keep personal holdings and the `PORTFOLIO_CONFIG_JSON` secret exclusively in
your private repository. Remove that secret from this public repository if it
was previously added. The public workflow runs tests only.

## Interpretation and limitations

Scores measure matches to screening rules, not probabilities of future returns.
Recovery horizons are review windows, and risk/target levels are prompts for
reassessment. Weakest-ranked candidates are not necessarily sell signals.
Headline sentiment is a simple keyword model. Data can be delayed or unavailable;
large universes can encounter provider limits. This software executes no trades.

For educational research only. Outputs are not personalized investment advice
or guarantees. Verify data and consider your own investment horizon and risk.

## License

MIT; see LICENSE.
