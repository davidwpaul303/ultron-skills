#!/usr/bin/env python3
"""
Portfolio Analysis Helper
Provides complex portfolio analytics beyond simple jq queries
"""

import json
import sys
from pathlib import Path
from datetime import datetime

PORTFOLIO_FILE = "/opt/ultron-fortress/data/portfolio.json"

def load_portfolio():
    """Load portfolio data"""
    with open(PORTFOLIO_FILE) as f:
        return json.load(f)

def analyze_concentration(portfolio):
    """Calculate asset/sector concentration"""
    # This is a placeholder - would need holdings data to calculate properly
    print("Tech Concentration Analysis:")
    print("(Requires detailed holdings data - coming when Plaid connects)")
    print("")
    print("Current estimates from unrealized losses:")
    
    unrealized = portfolio.get('pl', {}).get('unrealized_by_account', [])
    
    for account in unrealized:
        if account.get('unrealized_gain_loss', 0) < 0:
            print(f"  {account['account']}: ${account['unrealized_gain_loss']:,.0f}")

def analyze_changes(portfolio):
    """Compare current vs historical snapshots"""
    print("Portfolio Changes:")
    print("(Historical comparison requires storing snapshots over time)")
    print("")
    print(f"Current Net Worth: ${portfolio['networth']['total_net_worth']:,.2f}")
    print(f"Data as of: {portfolio['metadata']['data_as_of']}")

def identify_tax_loss_harvest(portfolio):
    """Find tax-loss harvesting opportunities"""
    print("Tax-Loss Harvesting Opportunities:")
    print("")
    
    unrealized = portfolio.get('pl', {}).get('unrealized_by_account', [])
    
    losses = [acc for acc in unrealized if acc.get('unrealized_gain_loss', 0) < -10000]
    
    if losses:
        print("Positions with >$10K unrealized losses:")
        for acc in sorted(losses, key=lambda x: x['unrealized_gain_loss']):
            print(f"  {acc['account']}: ${acc['unrealized_gain_loss']:,.0f}")
    else:
        print("No significant unrealized losses for harvesting")

def suggest_rebalance(portfolio):
    """Suggest rebalancing moves"""
    print("Rebalancing Suggestions:")
    print("(Requires target allocation policy)")
    print("")
    
    networth = portfolio['networth']
    liquid = networth['liquid_assets']
    alternatives = networth['alternative_assets']
    
    alt_pct = (alternatives / networth['total_net_worth']) * 100
    
    print(f"Current Allocation:")
    print(f"  Liquid: ${liquid:,.0f} ({(liquid/networth['total_net_worth'])*100:.1f}%)")
    print(f"  Alternatives: ${alternatives:,.0f} ({alt_pct:.1f}%)")
    print("")
    
    if alt_pct < 5:
        print("⚠️ Alternatives allocation low - consider increasing to 5-10%")

def main():
    if len(sys.argv) < 2:
        print("Usage: analyze_portfolio.py [concentration|changes|tax-loss|rebalance]")
        sys.exit(1)
    
    query_type = sys.argv[1]
    portfolio = load_portfolio()
    
    if query_type == 'concentration':
        analyze_concentration(portfolio)
    elif query_type == 'changes':
        analyze_changes(portfolio)
    elif query_type == 'tax-loss':
        identify_tax_loss_harvest(portfolio)
    elif query_type == 'rebalance':
        suggest_rebalance(portfolio)
    else:
        print(f"Unknown query type: {query_type}")
        sys.exit(1)

if __name__ == '__main__':
    main()
