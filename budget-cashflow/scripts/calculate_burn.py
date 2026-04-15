#!/usr/bin/env python3
"""
Calculate burn rate and spending analysis
"""

import json
import sys
import argparse
from pathlib import Path

PORTFOLIO_FILE = "/opt/ultron-fortress/data/portfolio.json"

def load_portfolio():
    with open(PORTFOLIO_FILE) as f:
        return json.load(f)

def calculate_living_expenses(portfolio, exclude_taxes=False, exclude_charity=False):
    """Calculate living expenses excluding specified categories"""
    expenses = portfolio['pl']['expenses']
    total = portfolio['income_summary']['total_expenses']
    
    excluded = 0
    
    if exclude_taxes:
        excluded += expenses.get('taxes_total', 0)
    
    if exclude_charity:
        excluded += expenses.get('charitable_contributions', 0)
    
    living_expenses = total - excluded
    months = portfolio['cash_flow']['months_in_period']
    monthly = living_expenses / months
    
    print(f"Living Expenses Analysis (Q1 2026):")
    print(f"")
    print(f"Total Expenses: ${total:,.2f}")
    if exclude_taxes:
        print(f"  - Taxes: -${expenses.get('taxes_total', 0):,.2f}")
    if exclude_charity:
        print(f"  - Charity: -${expenses.get('charitable_contributions', 0):,.2f}")
    print(f"= Living Expenses: ${living_expenses:,.2f}")
    print(f"")
    print(f"Monthly Average: ${monthly:,.2f}")
    print(f"Annual Run Rate: ${monthly * 12:,.2f}")

def project_annual(portfolio):
    """Project full year based on YTD"""
    months = portfolio['cash_flow']['months_in_period']
    multiplier = 12 / months
    
    ytd_income = portfolio['income_summary']['total_income']
    ytd_expenses = portfolio['income_summary']['total_expenses']
    ytd_net = portfolio['income_summary']['net_operating_income']
    
    annual_income = ytd_income * multiplier
    annual_expenses = ytd_expenses * multiplier
    annual_net = ytd_net * multiplier
    
    print(f"Annual Projection (based on {months} months YTD):")
    print(f"")
    print(f"YTD Actuals:")
    print(f"  Income: ${ytd_income:,.2f}")
    print(f"  Expenses: ${ytd_expenses:,.2f}")
    print(f"  Net: ${ytd_net:,.2f}")
    print(f"")
    print(f"Projected Full Year:")
    print(f"  Income: ${annual_income:,.2f}")
    print(f"  Expenses: ${annual_expenses:,.2f}")
    print(f"  Net: ${annual_net:,.2f}")

def compare_budget(portfolio):
    """Compare budget vs actual"""
    projections = portfolio['projections_and_budget']
    
    budget_income = projections['annual_projected_income']['total']
    ytd_income = projections['ytd_actual_income']['total']
    
    budget_expenses = projections['annual_budgeted_expenses']
    ytd_expenses = projections['ytd_actual_expenses']
    
    months = portfolio['cash_flow']['months_in_period']
    pct_complete = (months / 12) * 100
    
    income_target = budget_income * (months / 12)
    expense_target = budget_expenses * (months / 12)
    
    income_variance = ytd_income - income_target
    expense_variance = ytd_expenses - expense_target
    
    print(f"Budget vs Actual ({months} months, {pct_complete:.0f}% of year):")
    print(f"")
    print(f"Income:")
    print(f"  Annual Budget: ${budget_income:,.2f}")
    print(f"  YTD Target: ${income_target:,.2f}")
    print(f"  YTD Actual: ${ytd_income:,.2f}")
    print(f"  Variance: ${income_variance:,.2f} ({(income_variance/income_target)*100:+.1f}%)")
    print(f"")
    print(f"Expenses:")
    print(f"  Annual Budget: ${budget_expenses:,.2f}")
    print(f"  YTD Target: ${expense_target:,.2f}")
    print(f"  YTD Actual: ${ytd_expenses:,.2f}")
    print(f"  Variance: ${expense_variance:,.2f} ({(expense_variance/expense_target)*100:+.1f}%)")

def main():
    parser = argparse.ArgumentParser(description='Analyze burn rate and spending')
    parser.add_argument('--exclude-taxes', action='store_true', help='Exclude taxes from expenses')
    parser.add_argument('--exclude-charity', action='store_true', help='Exclude charitable giving')
    parser.add_argument('--project-annual', action='store_true', help='Project full year from YTD')
    parser.add_argument('--compare-budget', action='store_true', help='Compare budget vs actual')
    
    args = parser.parse_args()
    
    portfolio = load_portfolio()
    
    if args.project_annual:
        project_annual(portfolio)
    elif args.compare_budget:
        compare_budget(portfolio)
    else:
        calculate_living_expenses(portfolio, args.exclude_taxes, args.exclude_charity)

if __name__ == '__main__':
    main()
