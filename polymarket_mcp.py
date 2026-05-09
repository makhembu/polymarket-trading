#!/usr/bin/env python3
"""Polymarket MCP Server - Connect to Polymarket APIs"""

import json
import requests
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("polymarket")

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

@mcp.tool()
def get_markets(limit: int = 20) -> dict:
    """Get trending markets from Polymarket"""
    url = f"{GAMMA_API}/markets"
    params = {"limit": limit}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def search_markets(query: str) -> dict:
    """Search markets by query string"""
    url = f"{GAMMA_API}/search/markets"
    params = {"q": query}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_market(market_id: str) -> dict:
    """Get specific market details by ID"""
    url = f"{GAMMA_API}/markets/{market_id}"
    resp = requests.get(url)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_positions(address: str = ADDRESS) -> dict:
    """Get current positions for a user"""
    url = f"{DATA_API}/positions"
    params = {"user": address, "limit": 50}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_trades(address: str = ADDRESS, limit: int = 20) -> dict:
    """Get user activity (trades, splits, merges, redeems)"""
    url = f"{DATA_API}/activity"
    params = {"user": address, "limit": limit, "type": "TRADE"}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_user_value(address: str = ADDRESS) -> dict:
    """Get total value of user's positions"""
    url = f"{DATA_API}/value"
    params = {"user": address}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_orderbook(token_id: str) -> dict:
    """Get orderbook for a specific token"""
    url = f"{CLOB_API}/book"
    params = {"token_id": token_id}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_midpoint(token_id: str) -> dict:
    """Get midpoint price for a token"""
    url = f"{CLOB_API}/midpoint"
    params = {"token_id": token_id}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_orders() -> dict:
    """Get authenticated user orders"""
    url = f"{CLOB_API}/data/orders"
    resp = requests.get(url, headers=get_headers())
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def get_activity(address: str = ADDRESS, limit: int = 20) -> dict:
    """Get user activity feed (trades, splits, merges, redeems, rewards)"""
    url = f"{DATA_API}/activity"
    params = {"user": address, "limit": limit}
    resp = requests.get(url, params=params)
    resp.raise_for_status()
    return resp.json()

@mcp.tool()
def test_connection() -> dict:
    """Test connection to Polymarket APIs"""
    result = {"gamma": False, "data": False, "clob": False, "address": ADDRESS}
    
    try:
        markets = get_markets(limit=1)
        result["gamma"] = True
        result["gamma_markets"] = len(markets) if isinstance(markets, list) else 1
    except Exception as e:
        result["gamma_error"] = str(e)
    
    try:
        value = get_user_value()
        result["data"] = True
        result["total_value"] = value.get("total", "N/A")
    except Exception as e:
        result["data_error"] = str(e)
    
    try:
        resp = requests.get(f"{CLOB_API}/hello")
        result["clob"] = resp.status_code == 200
    except Exception as e:
        result["clob_error"] = str(e)
    
    return result

if __name__ == "__main__":
    mcp.run()
