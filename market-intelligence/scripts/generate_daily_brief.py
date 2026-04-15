#!/usr/bin/env python3
"""
Generate formatted daily market brief
"""

import json
from datetime import datetime
from pathlib import Path

def load_market_data():
    """Load latest market snapshot"""
    data_file = Path('/opt/ultron-fortress/data/market_snapshot.json')
    
    if not data_file.exists():
        return None
    
    with open(data_file) as f:
        return json.load(f)

def load_portfolio():
    """Load portfolio data"""
    portfolio_file = Path('/opt/ultron-fortress/data/portfolio.json')
    
    if not portfolio_file.exists():
        return None
    
    with open(portfolio_file) as f:
        return json.load(f)

def format_pct(value):
    """Format percentage with color"""
    if value > 0:
        return f"+{value:.1f}%"
    else:
        return f"{value:.1f}%"

def format_price(value):
    """Format price with commas"""
    return f"${value:,.2f}"

def generate_brief(market_data, portfolio_data):
    """Generate formatted daily brief"""
    
    timestamp = datetime.now().strftime("%B %d, %Y")
    
    brief = f"""🌅 **ULTRON MARKET BRIEF - {timestamp}**

"""
    
    # Market Snapshot
    brief += "📊 **MARKET SNAPSHOT**\n"
    
    indices = market_data.get('indices', {})
    for name, data in indices.items():
        if data:
            brief += f"{name}: {format_price(data['price'])} ({format_pct(data['change_pct'])})"
            if name != list(indices.keys())[-1]:
                brief += " | "
    
    brief += "\n\n"
    
    # Portfolio Impact
    holdings_data = market_data.get('holdings', {})
    if holdings_data and portfolio_data:
        # Calculate approximate portfolio impact
        # (Simplified - actual calculation would need position sizes)
        avg_change = sum(d['change_pct'] for d in holdings_data.values() if d) / len(holdings_data)
        
        liquid_assets = portfolio_data['networth']['liquid_assets']
        estimated_impact = liquid_assets * (avg_change / 100)
        
        brief += f"💼 **YOUR PORTFOLIO IMPACT:** {format_pct(avg_change)} (est. {format_price(estimated_impact)})\n\n"
    
    # Top Holdings Analysis
    brief += "🎯 **TOP HOLDINGS ANALYSIS**\n\n"
    
    iv_data = market_data.get('iv_data', {})
    
    for ticker, price_data in holdings_data.items():
        if not price_data:
            continue
        
        brief += f"**{ticker}:** {format_price(price_data['price'])} ({format_pct(price_data['change_pct'])})\n"
        
        # Add IV data if available
        if ticker in iv_data:
            iv = iv_data[ticker]
            brief += f"  IV: {iv['iv']:.1f}% (Rank: {iv['iv_rank']})\n"
        
        brief += "\n"
    
    # Macro Context
    brief += "📈 **MACRO CONTEXT**\n\n"
    
    yields_data = market_data.get('yields', {})
    if '10Y Treasury' in yields_data and yields_data['10Y Treasury']:
        ten_year = yields_data['10Y Treasury']
        brief += f"📉 10Y Treasury: {ten_year['price']:.2f}% ({format_pct(ten_year['change_pct'])})\n"
    
    dxy_data = market_data.get('dxy')
    if dxy_data:
        brief += f"💵 DXY: {dxy_data['price']:.2f} ({format_pct(dxy_data['change_pct'])})\n"
    
    brief += "\n"
    
    # Portfolio implications
    brief += "🎯 **PORTFOLIO IMPLICATIONS:**\n"
    
    if '10Y Treasury' in yields_data and yields_data['10Y Treasury']:
        change = yields_data['10Y Treasury']['change_pct']
        if change < 0:
            brief += "✅ Falling yields support tech valuation multiples\n"
        else:
            brief += "⚠️ Rising yields pressure tech valuations\n"
    
    # Fortress context
    brief += "\n💰 **FORTRESS TRADES**\n"
    
    if portfolio_data:
        # This would pull from build_trades.py output
        brief += "Open positions: [to be integrated with fortress data]\n"
    
    return brief

def main():
    """Generate and print daily brief"""
    
    market_data = load_market_data()
    if not market_data:
        print("❌ No market data found. Run fetch_market_data.py first.")
        return
    
    portfolio_data = load_portfolio()
    
    brief = generate_brief(market_data, portfolio_data)
    
    print(brief)
    
    # Also save to file
    output_file = Path('/opt/ultron-fortress/data/daily_brief.txt')
    with open(output_file, 'w') as f:
        f.write(brief)
    
    print(f"\n✅ Brief saved to {output_file}")

if __name__ == '__main__':
    main()
