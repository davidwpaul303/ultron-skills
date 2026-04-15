---
name: portfolio-analysis
description: Analyze David Paul's investment portfolio from portfolio.json (Fidelity accounts, alternatives, crypto, real estate). Use when asked about networth, holdings, positions, account balances, asset allocation, concentration risk, unrealized gains/losses, alternative investments (PE/VC funds), crypto holdings, bond ladder, income projections, or portfolio changes over time. Triggers on questions like "What's my networth?", "Show me my biggest losses", "Am I over-concentrated in tech?", "What are my unfunded commitments?", "How's my crypto doing?".
---

# Portfolio Analysis Skill

Query and analyze David Paul's complete financial portfolio using live data from `/opt/ultron-fortress/data/portfolio.json`.

## Data Source

**Primary file:** `/opt/ultron-fortress/data/portfolio.json`

This file contains:
- Networth breakdown by entity (trusts, tax-advantaged, alternatives)
- Holdings (stocks, bonds, options, funds)
- Account balances (Fidelity, BOA, credit cards)
- Alternative investments (PE/VC/Credit funds with IRR/TVPI/DPI metrics)
- Crypto holdings (BTC, other assets)
- Fixed income (bonds, bond funds, treasuries)
- Real estate (properties, RE funds)
- Liabilities (mortgages, credit cards)
- Cash flow analysis
- Income projections

**Schema documentation:** `/root/.openclaw/workspace/ULTRON_INTEGRATION.md`

## Common Queries

### Networth Questions

**"What's my networth?"**
```bash
jq '.networth.total_net_worth' /opt/ultron-fortress/data/portfolio.json
```

**"Break down my networth by asset class"**
```bash
jq '.networth | {liquid: .liquid_assets, alternatives: .alternative_assets, real_estate_funds: .real_estate_funds, crypto: .crypto_assets, fixed_assets: .fixed_assets, liabilities: .total_liabilities}' /opt/ultron-fortress/data/portfolio.json
```

**"What's my liquid networth?"**
```bash
jq '.networth.liquid_assets - .networth.total_liabilities' /opt/ultron-fortress/data/portfolio.json
```

### Holdings & Positions

**"Show me my biggest unrealized losses"**
```bash
jq '.pl.unrealized_by_account | sort_by(.unrealized_gain_loss) | .[0:5]' /opt/ultron-fortress/data/portfolio.json
```

**"What's my tech concentration?"**
Read holdings, identify tech stocks (AAPL, AMZN, GOOG, GOOGL, NVDA, AVGO, MSFT, META, etc.), sum values, divide by total liquid assets.

**"List all my positions"**
```bash
jq '.fidelity.accounts' /opt/ultron-fortress/data/portfolio.json
```

### Cash & Liquidity

**"How much cash do I have?"**
```bash
jq '.networth.operating_cash_detail' /opt/ultron-fortress/data/portfolio.json
```

**"What's my cash runway?"**
```bash
jq '.cash_flow | {cash_available, monthly_burn_rate, runway_months: .cash_runway_months}' /opt/ultron-fortress/data/portfolio.json
```

### Alternative Investments

**"Show me PE/VC fund performance"**
```bash
jq '.alternatives.pe_vc_credit | to_entries | map({fund: .key, nav: .value.nav, irr: .value.irr, tvpi: .value.tvpi, dpi: .value.dpi})' /opt/ultron-fortress/data/portfolio.json
```

**"What unfunded commitments do I have?"**
```bash
jq '.networth.unfunded_commitments' /opt/ultron-fortress/data/portfolio.json
```

**"Which funds are outperforming?"**
```bash
jq '.alternatives.pe_vc_credit | to_entries | map(select(.value.irr > 15)) | map({fund: .key, irr: .value.irr, tvpi: .value.tvpi})' /opt/ultron-fortress/data/portfolio.json
```

### Income & Expenses

**"What's my YTD income?"**
```bash
jq '.income_summary.total_income' /opt/ultron-fortress/data/portfolio.json
```

**"What's my monthly burn rate?"**
```bash
jq '.cash_flow.monthly_burn_rate' /opt/ultron-fortress/data/portfolio.json
```

**"Show me income vs expenses"**
```bash
jq '.income_summary | {income: .total_income, expenses: .total_expenses, net: .net_operating_income}' /opt/ultron-fortress/data/portfolio.json
```

### Crypto

**"How's my crypto doing?"**
```bash
jq '.crypto | {total_value, holdings: .holdings | map({symbol, quantity, value: .market_value})}' /opt/ultron-fortress/data/portfolio.json
```

### Fixed Income

**"When do my bonds mature?"**
```bash
jq '.fixed_income.maturities_by_year' /opt/ultron-fortress/data/portfolio.json
```

**"What's my bond coupon income?"**
```bash
jq '.fixed_income.summary.total_annual_income' /opt/ultron-fortress/data/portfolio.json
```

## Analysis Scripts

For complex analysis, use the Python helper:

**Run portfolio analysis:**
```bash
python3 scripts/analyze_portfolio.py [query_type]
```

Query types:
- `concentration` - Calculate sector/asset concentration
- `changes` - Compare current vs historical snapshots
- `tax-loss` - Identify tax-loss harvesting opportunities
- `rebalance` - Suggest rebalancing moves

## Formatting Responses

**When answering portfolio questions:**

1. **Lead with the number** - "$24.5M" not "Your networth is..."
2. **Show breakdown** - Don't just say total, show components
3. **Add context** - "Up 5% from last quarter" or "Tech is 74% (2x S&P's 35%)"
4. **Use emoji** - ✅ for good, ⚠️ for warnings, 📊 for data
5. **Be concise** - Financial data should be scannable

**Example good response:**
```
💰 Net Worth: $24.52M

Breakdown:
- Liquid: $21.9M (89%)
- Alternatives: $665K (3%)
- Real Estate: $627K (3%)
- Crypto: $262K (1%)
- Fixed Assets: $1.48M (6%)
- Liabilities: -$979K

✅ Cash runway: 29 months @ $46K/mo burn
⚠️ Tech concentration: 74% (high)
```

## Data Updates

**When Plaid connects (soon):**
- Data will auto-update daily
- Real-time positions/balances
- Live transaction feed

**For now:**
- Data as of: Check `.metadata.data_as_of` in JSON
- Manual updates from dashboard exports

## References

For detailed schema and field definitions, read:
```bash
cat /root/.openclaw/workspace/ULTRON_INTEGRATION.md
```
