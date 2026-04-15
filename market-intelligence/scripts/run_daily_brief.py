#!/usr/bin/env python3
"""
All-in-one daily brief runner
Fetches data, generates brief, outputs result
"""

import subprocess
import sys
from pathlib import Path

def run_script(script_name):
    """Run a Python script and return success status"""
    script_path = Path(__file__).parent / script_name
    
    try:
        result = subprocess.run(
            [sys.executable, str(script_path)],
            capture_output=True,
            text=True,
            check=True
        )
        return True, result.stdout
    except subprocess.CalledProcessError as e:
        return False, e.stderr

def main():
    """Run full daily brief workflow"""
    
    print("=" * 60)
    print("ULTRON DAILY MARKET BRIEF")
    print("=" * 60)
    print()
    
    # Step 1: Fetch market data
    print("[1/3] Fetching market data...")
    success, output = run_script('fetch_market_data.py')
    if not success:
        print(f"❌ Failed to fetch market data:\n{output}")
        return 1
    
    # Step 2: Fetch news (optional, don't fail if it errors)
    print("[2/3] Fetching news...")
    run_script('fetch_news.py')  # Ignore failures
    
    # Step 3: Generate brief
    print("[3/3] Generating brief...")
    success, output = run_script('generate_daily_brief.py')
    if not success:
        print(f"❌ Failed to generate brief:\n{output}")
        return 1
    
    # Print the brief
    print()
    print("=" * 60)
    print(output)
    print("=" * 60)
    
    return 0

if __name__ == '__main__':
    sys.exit(main())
