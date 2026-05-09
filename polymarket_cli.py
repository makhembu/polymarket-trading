#!/usr/bin/env python3
"""Polymarket CLI - Connect to Polymarket APIs and fetch data"""

import os
import json
import requests
from datetime import datetime

# API Configuration
GAMMA_API = "https://gamma-api.polymarket.com"
DATA_API = "https://data-api.polymarket.com"
CLOB_API = "https://clob.polymarket.com"

# Your API Credentials
API_KEY = "019dcae2-284d-74d7-b9f9-6a8c55582434"
ADDRESS = "0xa6df11728228ef522bf4bc0728416652807b0095"

def get_headers():
    """Get headers for authenticated CLOB requests"""
    return {
        "API_KEY": API_KEY,
        "Content-Type": "application/json"
    }

# Gamma API - Markets & Discovery
def get_markets(limit=20):
    """Get trending markets"""
    url = f"{GAMMA_API}/markets"
    params = {"limit": limit}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

def search_markets(query):
    """Search markets by query"""
    url = f"{GAMMA_API}/search/markets"
    params = {"q": query}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

def get_market(market_id):
    """Get specific market details"""
    url = f"{GAMMA_API}/markets/{market_id}"
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.json()

# Data API - Positions & Activity
def get_positions(address=None):
    """Get user positions"""
    address = address or ADDRESS
    url = f"{DATA_API}/positions"
    params = {"user": address, "sizeThreshold": "0.01"}
    resp = requests.get(url, params=params)
    if resp.status_code == 404:
        return {"positions": []}
    resp.raise_for_status()
    return resp.json()

def get_trades(address=None, limit=20):
    """Get user trades"""
    address = address or ADDRESS
    url = f"{DATA_API}/trades"
    params = {"user": address, "limit": limit}
    resp = requests.get(url, params=params)
    if resp.status_code == 404:
        return {"trades": []}
    resp.raise_for_status()
    return resp.json()

def get_balance(address=None):
    """Get user balance"""
    address = address or ADDRESS
    url = f"{DATA_API}/value"
    params = {"user": address}
    resp = requests.get(url, params=params)
    if resp.status_code == 404:
        return {"value": 0}
    resp.raise_for_status()
    return resp.json()

# CLOB API - Orderbook & Trading
def get_orderbook(token_id):
    """Get orderbook for a market"""
    url = f"{CLOB_API}/book"
    params = {"token_id": token_id}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

def get_prices(token_ids):
    """Get prices for tokens"""
    url = f"{CLOB_API}/prices"
    params = {"token_ids": token_ids}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

def get_midpoint(token_id):
    """Get midpoint price for a token"""
    url = f"{CLOB_API}/midpoint"
    params = {"token_id": token_id}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

# Authenticated CLOB endpoints
def get_orders():
    """Get user orders"""
    url = f"{CLOB_API}/data/orders"
    resp = requests.get(url, headers=get_headers())
    resp.raise_for_status()
    return resp.json()

def get_trades_authenticated():
    """Get authenticated user trades"""
    url = f"{CLOB_API}/data/trades"
    resp = requests.get(url, headers=get_headers())
    resp.raise_for_status()
    return resp.json()

def test_connection():
    """Test API connection"""
    print("Testing Polymarket API connection...")
    try:
        # Test Gamma API
        markets = get_markets(limit=1)
        print(f"✓ Gamma API connected - {len(markets)} market(s) retrieved")
        
        # Test Data API
        balance = get_balance()
        print(f"✓ Data API connected - Balance: {balance.get('balance', 'N/A')}")
        
        # Test CLOB API
        resp = requests.get(f"{CLOB_API}/hello")
        print(f"✓ CLOB API connected - {resp.status_code}")
        
        print(f"\nConnected as: {ADDRESS}")
        return True
    except Exception as e:
        print(f"✗ Connection failed: {e}")
        return False

def main():
    import sys
    
    if len(sys.argv) < 2:
        print("Polymarket CLI")
        print("Usage: python polymarket_cli.py <command> [args]")
        print("\nCommands:")
        print("  test              - Test API connection")
        print("  markets [limit]   - Get trending markets")
        print("  search <query>    - Search markets")
        print("  market <id>       - Get market details")
        print("  positions         - Get your positions")
        print("  trades            - Get your trades")
        print("  balance           - Get your balance")
        print("  orders            - Get your orders")
        print("  orderbook <id>    - Get orderbook for token")
        print("  midpoint <id>     - Get midpoint price")
        sys.exit(0)
    
    cmd = sys.argv[1]
    
    try:
        if cmd == "test":
            test_connection()
        
        elif cmd == "markets":
            limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
            data = get_markets(limit)
            print(json.dumps(data, indent=2))
        
        elif cmd == "search":
            query = sys.argv[2] if len(sys.argv) > 2 else ""
            data = search_markets(query)
            print(json.dumps(data, indent=2))
        
        elif cmd == "market":
            market_id = sys.argv[2] if len(sys.argv) > 2 else ""
            data = get_market(market_id)
            print(json.dumps(data, indent=2))
        
        elif cmd == "positions":
            data = get_positions()
            print(json.dumps(data, indent=2))
        
        elif cmd == "trades":
            data = get_trades()
            print(json.dumps(data, indent=2))
        
        elif cmd == "balance":
            data = get_balance()
            print(json.dumps(data, indent=2))
        
        elif cmd == "orders":
            data = get_orders()
            print(json.dumps(data, indent=2))
        
        elif cmd == "orderbook":
            token_id = sys.argv[2] if len(sys.argv) > 2 else ""
            data = get_orderbook(token_id)
            print(json.dumps(data, indent=2))
        
        elif cmd == "midpoint":
            token_id = sys.argv[2] if len(sys.argv) > 2 else ""
            data = get_midpoint(token_id)
            print(json.dumps(data, indent=2))
        
        else:
            print(f"Unknown command: {cmd}")
            sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
