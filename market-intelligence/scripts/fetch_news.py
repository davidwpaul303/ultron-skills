#!/usr/bin/env python3
"""
Fetch news and narratives for market brief
Uses web scraping for free news headlines
"""

import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime
from pathlib import Path

def scrape_cnbc_headlines():
    """Scrape top headlines from CNBC"""
    try:
        url = "https://www.cnbc.com/markets/"
        headers = {'User-Agent': 'Mozilla/5.0'}
        resp = requests.get(url, headers=headers, timeout=10)
        
        soup = BeautifulSoup(resp.text, 'html.parser')
        headlines = []
        
        # Find headline elements (structure may change)
        for item in soup.find_all('a', class_='Card-title')[:5]:
            headlines.append(item.get_text().strip())
        
        return headlines
    except Exception as e:
        print(f"Error scraping CNBC: {e}")
        return []

def scrape_bloomberg_headlines():
    """Scrape top headlines from Bloomberg"""
    try:
        url = "https://www.bloomberg.com/markets"
        headers = {'User-Agent': 'Mozilla/5.0'}
        resp = requests.get(url, headers=headers, timeout=10)
        
        soup = BeautifulSoup(resp.text, 'html.parser')
        headlines = []
        
        # Find headline elements
        for item in soup.find_all('a', {'data-component': 'headline-link'})[:5]:
            headlines.append(item.get_text().strip())
        
        return headlines
    except Exception as e:
        print(f"Error scraping Bloomberg: {e}")
        return []

def get_stock_news(ticker):
    """Get news for specific ticker using yfinance"""
    try:
        import yfinance as yf
        stock = yf.Ticker(ticker)
        news = stock.news
        
        if news:
            # Return top 3 headlines
            return [item.get('title', '') for item in news[:3]]
        return []
    except Exception as e:
        print(f"Error getting news for {ticker}: {e}")
        return []

def main():
    """Fetch news and save to JSON"""
    
    print("Fetching news...")
    
    news_data = {
        'timestamp': datetime.now().isoformat(),
        'market_headlines': [],
        'ticker_news': {}
    }
    
    # Get general market news
    print("  CNBC headlines...")
    cnbc = scrape_cnbc_headlines()
    if cnbc:
        news_data['market_headlines'].extend(cnbc)
    
    print("  Bloomberg headlines...")
    bloomberg = scrape_bloomberg_headlines()
    if bloomberg:
        news_data['market_headlines'].extend(bloomberg)
    
    # Get ticker-specific news for major holdings
    print("  Ticker-specific news...")
    tickers = ['NVDA', 'AVGO', 'GOOG', 'AMZN', 'AAPL']
    
    for ticker in tickers:
        print(f"    {ticker}...")
        ticker_headlines = get_stock_news(ticker)
        if ticker_headlines:
            news_data['ticker_news'][ticker] = ticker_headlines
    
    # Save to file
    output_file = Path('/opt/ultron-fortress/data/market_news.json')
    with open(output_file, 'w') as f:
        json.dump(news_data, f, indent=2)
    
    print(f"✅ News saved to {output_file}")
    
    return news_data

if __name__ == '__main__':
    main()
