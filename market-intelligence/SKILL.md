---
name: market-intelligence
description: Generate daily market intelligence briefs with macro context, portfolio impact analysis, and trading narratives. Use when asked for "daily brief", "market update", "what happened today", "how's the market", "portfolio impact", or to generate morning/evening market summaries. Provides indices performance, treasury yields, dollar strength, IV analysis via Massive.com, news headlines, and implications for David's concentrated tech portfolio.
---

# Market Intelligence & Daily Brief

Generate comprehensive daily market briefs combining macro data, portfolio impact, and market narratives.

## Quick Start

**Generate today's brief:**
```bash
python3 scripts/run_daily_brief.py
```

**Manual workflow:**
```bash
# 1. Fetch market data
python3 scripts/fetch_market_data.py

# 2. Fetch news (optional)
python3 scripts/fetch_news.py

# 3. Generate brief
python3 scripts/generate_daily_brief.py
```

## What's Included

### Market Snapshot
- Major indices (SPY, QQQ, DIA, VIX)
- Daily price changes and percentages
- Market breadth indicators

### Portfolio Impact
- Estimated daily P&L based on holdings
- Top positions performance (NVDA, AVGO, GOOG, GOOGL, AMZN, AAPL, MSFT, META)
- Concentration risk updates

### Macro Context
- Treasury yields (10Y, 30Y, 5Y)
- US Dollar Index (DXY)
- Implications for tech-heavy portfolio

### Options Intelligence (via Massive.com)
- IV levels and trends
- IV Rank for major holdings
- Premium opportunity identification

### News & Narratives
- Market headlines (CNBC, Bloomberg)
- Ticker-specific news for holdings
- Narrative synthesis

### Fortress Integration
- Open positions summary
- Upcoming expirations
- P&L updates

## Data Sources

### Free Sources
- **yfinance** - Stock prices, indices, treasury yields
- **Web scraping** - CNBC, Bloomberg headlines
- **yfinance news** - Ticker-specific news

### Premium Sources
- **Massive.com API** - Options IV, flow, earnings data
  - API key stored in: `/opt/ultron-fortress/.env`
  - Endpoint: `https://api.massive.com/v3/`

## Scripts

### fetch_market_data.py
Fetches:
- Indices (SPY, QQQ, DIA, VIX)
- Treasury yields
- DXY
- Portfolio holdings prices
- IV data from Massive

**Output:** `/opt/ultron-fortress/data/market_snapshot.json`

### fetch_news.py
Fetches:
- CNBC headlines
- Bloomberg headlines
- Ticker-specific news (yfinance)

**Output:** `/opt/ultron-fortress/data/market_news.json`

### generate_daily_brief.py
Combines market data + portfolio data → formatted brief

**Output:** 
- Console (formatted Markdown)
- `/opt/ultron-fortress/data/daily_brief.txt`

### run_daily_brief.py
All-in-one: fetch data → fetch news → generate brief

## Automation

**Set up daily cron job:**
```bash
# Add to crontab (8am UTC = 12am PST)
0 8 * * * cd /root/.openclaw/skills/market-intelligence && python3 scripts/run_daily_brief.py
```

**Or use OpenClaw cron:**
```javascript
{
  "name": "Daily Market Brief",
  "schedule": { "kind": "cron", "expr": "0 8 * * *", "tz": "UTC" },
  "payload": { "kind": "agentTurn", "message": "Run the daily market brief and send it to me" },
  "sessionTarget": "isolated",
  "delivery": { "mode": "announce" }
}
```

## Customization

### Add/Remove Tickers
Edit `get_portfolio_holdings()` in `fetch_market_data.py`:
```python
return ['NVDA', 'AVGO', 'GOOG', 'GOOGL', 'AMZN', 'AAPL', 'YOUR_TICKER']
```

### Adjust Brief Format
Edit `generate_brief()` in `generate_daily_brief.py`

### Add More Data Sources
- Polygon.io (real-time + news)
- Benzinga (analyst ratings, earnings calendar)
- FRED API (detailed macro data)

## Output Format

```
🌅 ULTRON MARKET BRIEF - April 16, 2026

📊 MARKET SNAPSHOT
S&P 500: $520.45 (+0.8%) | Nasdaq: $445.23 (+1.2%) | VIX: 14.2 (-5%)

💼 YOUR PORTFOLIO IMPACT: +$245K (+1.0%)

🎯 TOP HOLDINGS ANALYSIS

NVDA: $189.20 (+1.5%)
  IV: 34.2% (Rank: 92)
  📰 Jensen Huang interview drives AI optimism

AVGO: $368.10 (-0.6%)
  📰 Mixed guidance, supply chain concerns
  ⚠️ YOUR POSITION: 5 contracts underwater

📈 MACRO CONTEXT
📉 10Y Treasury: 4.35% (-2bps)
💵 DXY: 103.2 (-0.3%)

🎯 PORTFOLIO IMPLICATIONS:
✅ Falling yields support tech valuations
```

## Integration with Portfolio

The brief automatically:
- Loads portfolio.json for networth/holdings
- Calculates estimated daily P&L
- Highlights positions with large moves
- Flags upcoming earnings for open trades

## Massive.com API Notes

**Current implementation:** Uses fortress API key

**Available data:**
- Stock IV, IV Rank, IV Percentile
- Option chain data
- Earnings IV crush forecasts
- Options flow (unusual activity)

**Rate limits:** Check Massive docs for your plan

**Future enhancements:**
- Options flow alerts
- Unusual activity detection
- Earnings IV crush calendars

## Troubleshooting

**"No market data found"**
→ Run `fetch_market_data.py` first

**yfinance errors:**
→ Yahoo Finance API can be flaky; retry or use alternative source

**News scraping fails:**
→ Website structure changed; update selectors in `fetch_news.py`

**Massive API errors:**
→ Check API key in `/opt/ultron-fortress/.env`

## Future Enhancements

- [ ] Real-time updates (via websocket)
- [ ] Options flow alerts
- [ ] Sector rotation analysis
- [ ] Correlation matrix (holdings vs SPY)
- [ ] Earnings calendar integration
- [ ] Fed calendar (FOMC meetings, speakers)
- [ ] Economic data releases (CPI, jobs, etc.)
- [ ] Analyst upgrades/downgrades
- [ ] Insider trading activity
