#!/usr/bin/env python3
"""
Fetch market data from various sources
"""

import yfinance as yf
import requests
import json
from datetime import datetime, timedelta
from pathlib import Path

def get_stock_data(ticker):
    """Get stock price and change using yfinance"""
    try:
        stock = yf.Ticker(ticker)
        hist = stock.history(period='2d')
        
        if len(hist) < 2:
            return None
        
        current_price = hist['Close'].iloc[-1]
        prev_close = hist['Close'].iloc[-2]
        change = current_price - prev_close
        change_pct = (change / prev_close) * 100
        
        return {
            'ticker': ticker,
            'price': float(current_price),
            'change': float(change),
            'change_pct': float(change_pct),
            'prev_close': float(prev_close)
        }
    except Exception as e:
        print(f"Error fetching {ticker}: {e}")
        return None

def get_index_data():
    """Get major indices"""
    indices = {
        'SPY': 'S&P 500',
        'QQQ': 'Nasdaq',
        'DIA': 'Dow',
        '^VIX': 'VIX'
    }
    
    results = {}
    for ticker, name in indices.items():
        data = get_stock_data(ticker)
        if data:
            results[name] = data
    
    return results

def get_treasury_yields():
    """Get treasury yields"""
    bonds = {
        '^TNX': '10Y Treasury',
        '^TYX': '30Y Treasury',
        '^FVX': '5Y Treasury'
    }
    
    results = {}
    for ticker, name in bonds.items():
        data = get_stock_data(ticker)
        if data:
            results[name] = data
    
    return results

def get_dxy():
    """Get US Dollar Index"""
    return get_stock_data('DX-Y.NYB')

def get_massive_iv(ticker, api_key):
    """Get IV data from Massive - using same endpoint as fortress"""
    # Use a recent option contract to get IV
    # For now, just return placeholder until we implement proper Massive integration
    return None

def get_portfolio_holdings():
    """Get top holdings from portfolio.json"""
    # For now, return known major holdings
    # TODO: Parse actual holdings from portfolio unrealized_by_account
    return ['NVDA', 'AVGO', 'GOOG', 'GOOGL', 'AMZN', 'AAPL', 'MSFT', 'META']

def main():
    """Fetch all market data and save to JSON"""
    
    print("Fetching market data...")
    
    # Get indices
    print("  Indices...")
    indices = get_index_data()
    
    # Get yields
    print("  Treasury yields...")
    yields = get_treasury_yields()
    
    # Get DXY
    print("  Dollar index...")
    dxy = get_dxy()
    
    # Get portfolio holdings prices
    print("  Portfolio holdings...")
    holdings = get_portfolio_holdings()
    holdings_data = {}
    for ticker in holdings:
        data = get_stock_data(ticker)
        if data:
            holdings_data[ticker] = data
    
    # Combine all data
    market_data = {
        'timestamp': datetime.now().isoformat(),
        'date': datetime.now().strftime('%Y-%m-%d'),
        'indices': indices,
        'yields': yields,
        'dxy': dxy,
        'holdings': holdings_data
    }
    
    # Save to file
    output_file = Path('/opt/ultron-fortress/data/market_snapshot.json')
    output_file.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_file, 'w') as f:
        json.dump(market_data, f, indent=2)
    
    print(f"✅ Market data saved to {output_file}")
    
    return market_data

if __name__ == '__main__':
    main()
