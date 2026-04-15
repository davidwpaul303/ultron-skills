---
name: budget-cashflow
description: Track income, expenses, spending patterns, and cash flow for David Paul. Use when asked about monthly burn rate, spending by category, budget vs actual, cash runway, expense trends, or financial sustainability. Triggers on questions like "What's my burn rate?", "How much am I spending on X?", "Am I on budget?", "How long will my cash last?", "What are my biggest expenses?", "Compare spending vs last month".
---

# Budget & Cash Flow Skill

Analyze income, expenses, spending patterns, and cash sustainability using data from `portfolio.json`.

## Data Source

**Primary file:** `/opt/ultron-fortress/data/portfolio.json`

Key sections:
- `income_summary` - Total income, expenses, net operating income
- `pl.totals` - Detailed P&L breakdown
- `pl.expenses` - Categorized expenses
- `cash_flow` - Monthly burn rate, runway calculations
- `projections_and_budget` - Annual projections vs actuals

## Core Metrics

### Burn Rate

**Monthly burn rate:**
```bash
jq '.cash_flow.monthly_burn_rate' /opt/ultron-fortress/data/portfolio.json
```

**Average monthly income:**
```bash
jq '.cash_flow.avg_monthly_income' /opt/ultron-fortress/data/portfolio.json
```

**Average monthly expenses:**
```bash
jq '.cash_flow.avg_monthly_expenses' /opt/ultron-fortress/data/portfolio.json
```

### Cash Runway

**How long will cash last?**
```bash
jq '.cash_flow | {cash_available, monthly_burn: .monthly_burn_rate, runway_months: .cash_runway_months}' /opt/ultron-fortress/data/portfolio.json
```

### Income vs Expenses

**YTD summary:**
```bash
jq '.income_summary | {income: .total_income, expenses: .total_expenses, net: .net_operating_income}' /opt/ultron-fortress/data/portfolio.json
```

**Monthly average (Q1 2026):**
```bash
jq '.cash_flow | {months: .months_in_period, avg_income: .avg_monthly_income, avg_expenses: .avg_monthly_expenses, avg_burn: .avg_monthly_burn}' /opt/ultron-fortress/data/portfolio.json
```

## Expense Categories

### Living Expenses (Excluding Taxes & Giving)

**Calculate true living expenses:**
Use the helper script to exclude taxes and charitable giving:
```bash
python3 scripts/calculate_burn.py --exclude-taxes --exclude-charity
```

**Top expense categories:**
```bash
jq '.pl.expenses | to_entries | sort_by(-.value) | .[0:10] | map({category: .key, amount: .value})' /opt/ultron-fortress/data/portfolio.json
```

### Spending by Category

**Housing costs:**
```bash
jq '.pl.expenses | {mortgage: .mortgage_interest, hoa: (.hoa + .homeowners_poa), utilities: .utilities_and_home_services_total, maintenance: (.home_repairs + .home_maintenance), insurance: .homeowners_insurance} | add' /opt/ultron-fortress/data/portfolio.json
```

**Food & dining:**
```bash
jq '.pl.expenses.meals_and_entertainment_total' /opt/ultron-fortress/data/portfolio.json
```

**Child expenses:**
```bash
jq '.pl.expenses.child_related_expenses' /opt/ultron-fortress/data/portfolio.json
```

**Taxes:**
```bash
jq '.pl.expenses.taxes_total' /opt/ultron-fortress/data/portfolio.json
```

**Charitable giving:**
```bash
jq '.pl.expenses.charitable_contributions' /opt/ultron-fortress/data/portfolio.json
```

## Budget vs Actual

**Annual projections vs YTD:**
```bash
jq '.projections_and_budget | {projected_income: .annual_projected_income.total, ytd_income: .ytd_actual_income.total, projected_expenses: .annual_budgeted_expenses, ytd_expenses: .ytd_actual_expenses}' /opt/ultron-fortress/data/portfolio.json
```

**Extrapolate YTD to full year:**
```bash
python3 scripts/calculate_burn.py --project-annual
```

## Analysis Scripts

### calculate_burn.py

**Usage:**
```bash
python3 scripts/calculate_burn.py [OPTIONS]
```

**Options:**
- `--exclude-taxes` - Remove tax expenses
- `--exclude-charity` - Remove charitable giving
- `--project-annual` - Extrapolate YTD to annual
- `--compare-budget` - Show budget vs actual

**Examples:**

**True living expenses (no taxes/charity):**
```bash
python3 scripts/calculate_burn.py --exclude-taxes --exclude-charity
```
Output:
```
Monthly Living Expenses: $31,410
Annual Run Rate: $376,920
```

**Full year projection:**
```bash
python3 scripts/calculate_burn.py --project-annual
```
Output:
```
YTD (3 months):
  Income: $85,835
  Expenses: $222,509
  Net: -$136,674

Projected Annual:
  Income: $343,340
  Expenses: $890,036
  Net: -$546,696
```

## Spending Trends

**When Plaid connects:**
- Daily transaction feed
- Real-time spending by category
- Alerts on unusual spending
- Month-over-month comparisons

**For now:**
- Quarterly snapshots from statements
- Manual categorization
- Use helper scripts for analysis

## Formatting Responses

**When answering budget/spending questions:**

1. **Show both monthly and annual** - "$31K/mo ($372K/yr)"
2. **Break down major categories** - Housing, food, kids, etc.
3. **Compare to income** - "Spending $45K/mo but earning $29K/mo = -$16K/mo deficit"
4. **Add context** - "Travel expense spike this quarter ($14K) likely one-time"
5. **Highlight sustainability** - "Current burn: 29 months runway"

**Example good response:**
```
💸 Monthly Burn Rate: $45,558

Breakdown:
- Living Expenses: $31,410 (69%)
  - Housing: $9,569
  - Kids: $8,022
  - Food: $4,365
- Taxes: $29,065 (64%)
- Charity: $13,711 (30%)

Income vs Spending:
✅ Passive Income: $28,612/mo
❌ Total Burn: $45,558/mo
📉 Deficit: -$16,946/mo

Cash Runway: 29 months @ current burn
```

## Common Questions

**"What's my burn rate?"**
→ Show monthly burn, breakdown by category, compare to income

**"Am I spending more than last month?"**
→ (Requires historical data - coming with Plaid)

**"What's my biggest expense?"**
→ Show top 5 categories with amounts

**"How much am I spending on dining?"**
→ Extract meals_and_entertainment_total, show monthly average

**"Can I afford to spend $X more per month?"**
→ Calculate impact on cash runway

**"What's my true cost of living (no taxes/charity)?"**
→ Run calculate_burn.py --exclude-taxes --exclude-charity

## References

For P&L schema details and expense categorization:
```bash
cat /root/.openclaw/workspace/ULTRON_INTEGRATION.md
```
