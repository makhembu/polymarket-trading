#!/usr/bin/env python3
"""Test Polymarket MCP Tools"""

from polymarket_mcp import *
import json

print('=== Testing Polymarket MCP Tools ===\n')

# Test 1: Get markets
print('1. get_markets(limit=5):')
try:
    result = get_markets(limit=5)
    data = result[:2] if isinstance(result, list) else result
    print(json.dumps(data, indent=2, default=str)[:1000])
except Exception as e:
    print(f'Error: {e}')

print('\n' + '='*50 + '\n')

# Test 2: Search markets
print('2. search_markets("election") - using new search endpoint:')
try:
    url = "https://gamma-api.polymarket.com/search"
    resp = requests.get(url, params={"q": "election"})
    print(json.dumps(resp.json()[:2] if isinstance(resp.json(), list) else resp.json(), indent=2, default=str)[:1000])
except Exception as e:
    print(f'Error: {e}')

print('\n' + '='*50 + '\n')

# Test 3: Get positions
print('3. get_positions():')
try:
    result = get_positions()
    print(json.dumps(result[:2] if isinstance(result, list) else result, indent=2, default=str)[:1000])
except Exception as e:
    print(f'Error: {e}')

print('\n' + '='*50 + '\n')

# Test 4: Get user value
print('4. get_user_value():')
try:
    result = get_user_value()
    print(json.dumps(result, indent=2, default=str))
except Exception as e:
    print(f'Error: {e}')

print('\n' + '='*50 + '\n')

# Test 5: Get activity
print('5. get_activity(limit=5):')
try:
    result = get_activity(limit=5)
    print(json.dumps(result[:2] if isinstance(result, list) else result, indent=2, default=str)[:1000])
except Exception as e:
    print(f'Error: {e}')

print('\n' + '='*50 + '\n')

# Test 6: Test connection
print('6. test_connection():')
try:
    result = test_connection()
    print(json.dumps(result, indent=2, default=str))
except Exception as e:
    print(f'Error: {e}')
