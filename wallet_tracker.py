import requests
import json

POLYMARKET_DATA_API = "https://data-api.polymarket.com"

def get_positions(wallet_address: str) -> dict:
    """Get current positions for a wallet"""
    url = f"{POLYMARKET_DATA_API}/positions"
    params = {"user": wallet_address, "sizeThreshold": "0.01"}
    resp = requests.get(url, params=params)
    return resp.json()

def get_portfolio_value(wallet_address: str) -> float:
    """Get total portfolio value"""
    url = f"{POLYMARKET_DATA_API}/value"
    params = {"user": wallet_address}
    resp = requests.get(url, params=params)
    data = resp.json()
    if isinstance(data, list):
        for item in data:
            if item.get("user") == wallet_address:
                return float(item.get("value", 0))
    return 0.0

def get_trade_history(wallet_address: str, limit: int = 50) -> dict:
    """Get trade history"""
    url = f"{POLYMARKET_DATA_API}/trades"
    params = {"user": wallet_address, "limit": limit}
    resp = requests.get(url, params=params)
    return resp.json()

def get_activity(wallet_address: str) -> dict:
    """Get all activity (deposits, trades, etc)"""
    url = f"{POLYMARKET_DATA_API}/activity"
    params = {"user": wallet_address}
    resp = requests.get(url, params=params)
    return resp.json()

def track_wallet(wallet_address: str):
    """Track wallet and print summary"""
    print(f"\n{'='*50}")
    print(f"Wallet: {wallet_address}")
    print(f"{'='*50}")
    
    value = get_portfolio_value(wallet_address)
    print(f"Total Portfolio Value: ${value:,.2f}")
    
    positions = get_positions(wallet_address)
    if isinstance(positions, dict) and "positions" in positions:
        print(f"Open Positions: {len(positions['positions'])}")
        for pos in positions["positions"][:5]:
            print(f"  - {pos.get('outcome', 'N/A')}: {pos.get('size', 0)} @ ${pos.get('cost', 0)}")
    else:
        print(f"Open Positions: 0")
    
    trades = get_trade_history(wallet_address, limit=5)
    if isinstance(trades, dict) and "trades" in trades:
        print(f"Recent Trades: {len(trades['trades'])}")
    else:
        print(f"Recent Trades: 0")
    
    print(f"{'='*50}\n")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python wallet_tracker.py <WALLET_ADDRESS>")
        print("Example: python wallet_tracker.py 0x1234...")
        sys.exit(1)
    
    wallet = sys.argv[1]
    track_wallet(wallet)