# Polymarket API Research Summary

## API Architecture

Polymarket has **3 main APIs**:

### 1. Gamma API (`https://gamma-api.polymarket.com`)
**Purpose:** Market discovery, events, tags, search
**Auth:** None required (public)

```python
# Key endpoints
GET /events?active=true&limit=100          # List active events
GET /events/{id}                            # Get event by ID
GET /events?slug={slug}                     # Get event by slug
GET /markets?category=sports&limit=50       # List markets by category
GET /markets/{id}                           # Get market by ID
GET /public-search?q=election               # Search everything
GET /tags                                   # All tags/categories
GET /series                                 # Series (grouped events)
```

### 2. CLOB API (`https://clob.polymarket.com`)
**Purpose:** Orderbook, prices, trading
**Auth:** Mixed (public endpoints + authenticated for trading)

```python
# Public endpoints (no auth)
GET /book?token_id=0x123                    # Order book
GET /midpoint?token_id=0x123                # Midpoint price
GET /spread?token_id=0x123                  # Bid-ask spread
GET /prices?token_ids[]=0x123&token_ids[]=0x456  # Multiple prices
GET /prices-history?token_id=0x123&start=...&end=...  # Historical

# Authenticated endpoints (need API key)
POST /order                                 # Place order
DELETE /order                               # Cancel order
GET /orders                                 # Get open orders
GET /trades                                 # Get trade history
POST /heartbeat                             # Keep session alive
```

### 3. Data API (`https://data-api.polymarket.com`)
**Purpose:** User positions, trades, analytics
**Auth:** None required (public)

```python
# Key endpoints
GET /positions?user=0xa6df...               # Current positions
GET /closed-positions?user=0xa6df...        # Historical positions
GET /trades?market=0x...                    # Trade history for market
GET /holders?market=0x...                   # Top holders
GET /value?user=0xa6df...                   # Total portfolio value
GET /activity?user=0xa6df...                # Onchain activity
GET /leaderboard                            # Top traders
```

---

## Authentication

### For Trading (CLOB API)

Need to create API keys at: `https://polymarket.com/settings?tab=api`

Three signature types:
- **Type 0:** EOA wallet (direct private key)
- **Type 1:** POLY_PROXY (Magic Link proxy wallets)
- **Type 2:** GNOSIS_SAFE (multi-sig)

Headers required:
```
POLY_API_KEY: your_api_key
POLY_API_SECRET: your_api_secret
POLY_ADDRESS: your_wallet_address
POLY_SIGNATURE: hmac_signature
POLY_TIMESTAMP: unix_timestamp
```

---

## Builder Program

**What it is:** Route orders through your app → earn fee rebates + volume credit

**Your builder code:** Get from `https://polymarket.com/settings?tab=builder`

**Benefits:**
- Gasless transactions (Relayer covers gas)
- Fee rebates on matched orders
- Volume tracking on leaderboard
- Public attribution

**How to use:**
```python
from py_clob_client_v2 import ClobClient, OrderArgs, OrderType

client = ClobClient(
    host="https://clob.polymarket.com",
    chain_id=137,
    key=private_key,
    creds=api_creds,
)

# Attach builder code to every order
response = client.create_and_post_order(
    OrderArgs(
        token_id="0x...",
        price=0.55,
        size=100,
        side=BUY,
        builder_code="0xabc123...",  # YOUR builder code
    ),
    order_type=OrderType.GTC,
)
```

---

## Order Types

| Type | Description | Use Case |
|------|-------------|----------|
| **GTC** | Good-Til-Cancelled | Standard limit orders |
| **GTD** | Good-Til-Date | Auto-expire before events |
| **FOK** | Fill-Or-Kill | All-or-nothing market orders |
| **FAK** | Fill-And-Kill | Partial-fill market orders |
| **POST_ONLY** | Maker-only | Guarantee maker rebates |

---

## Key Trading Concepts

### Tick Sizes
Prices must conform to market tick size:
- `0.1` → 0.1, 0.2, 0.5
- `0.01` → 0.01, 0.50, 0.99
- `0.001` → 0.001, 0.500, 0.999

### Negative Risk
Multi-outcome markets (3+ outcomes) use Neg Risk CTF Exchange:
```python
is_neg_risk = client.get_neg_risk(token_id)
```

### Heartbeat
**CRITICAL:** Must send heartbeat every 5-10 seconds or ALL orders cancel:
```python
heartbeat_id = ""
while True:
    resp = client.post_heartbeat(heartbeat_id)
    heartbeat_id = resp["heartbeat_id"]
    time.sleep(5)
```

### Fees
- Standard fee: 2% on winnings
- Maker rebate: Earn back portion of fees
- Builder rebate: Additional cut for attributed orders

---

## Market Data Model

```json
{
  "event": {
    "id": "abc123",
    "title": "Who will win the election?",
    "markets": [
      {
        "id": "market_1",
        "token_id": "0x123",
        "question": "Will Trump win?",
        "outcomes": ["Yes", "No"],
        "outcomePrices": ["0.45", "0.55"],
        "volume": 1500000,
        "liquidity": 50000,
        "endDate": "2026-11-03T23:59:59Z",
        "enableOrderBook": true
      }
    ]
  }
}
```

---

## Official SDKs

### Python SDK
```bash
pip install py-clob-client-v2
```

```python
from py_clob_client_v2 import ClobClient
from py_clob_client_v2.order_builder.constants import BUY, SELL

# Initialize
client = ClobClient(
    host="https://clob.polymarket.com",
    chain_id=137,
    key=private_key,
    creds=api_creds,
)

# Public methods (no auth)
tick_size = client.get_tick_size(token_id)
neg_risk = client.get_neg_risk(token_id)
book = client.get_order_book(token_id)

# L2 methods (need auth)
order = client.create_and_post_order(
    OrderArgs(token_id=token_id, price=0.50, size=10, side=BUY),
    order_type=OrderType.GTC
)

# Get positions
positions = client.get_positions()
trades = client.get_trades()
```

---

## Rate Limits

| Tier | Requests/min | Requirements |
|------|--------------|--------------|
| Free | 60 | None |
| Verified | 300 | KYC verified |
| Builder | 1000+ | Active builder |

---

## WebSocket (Real-time)

```python
# Market channel (public)
wss://clob.polymarket.com/ws/market
# Subscribe to orderbook updates for token

# User channel (authenticated)
wss://clob.polymarket.com/ws/user
# Get order/trade updates in real-time

# Sports channel (public)
wss://clob.polymarket.com/ws/sports
# Live sports scores
```

---

## Common Errors

| Error | Meaning |
|-------|---------|
| `INVALID_ORDER_MIN_TICK_SIZE` | Price doesn't match tick size |
| `INVALID_ORDER_NOT_ENOUGH_BALANCE` | Insufficient balance |
| `INVALID_ORDER_EXPIRATION` | Expiration in past |
| `INVALID_POST_ONLY_ORDER` | Post-only would cross spread |
| `FOK_ORDER_NOT_FILLED_ERROR` | FOK couldn't fill entirely |

---

## Recommended Libraries

```python
# Official SDK
py-clob-client-v2

# HTTP client (for direct API calls)
requests
httpx

# WebSocket
websocket-client
websockets

# Data processing
pandas
numpy

# ML/AI
scikit-learn
torch (optional)

# Dashboard
streamlit
plotly

# Testing
pytest
pytest-asyncio
```

---

## Next Steps for Implementation

1. **Get API keys** from polymarket.com/settings
2. **Get builder code** from same page
3. **Install SDK:** `pip install py-clob-client-v2`
4. **Test public endpoints** first (no auth needed)
5. **Test authenticated endpoints** with small orders
6. **Implement heartbeat** before placing resting orders
7. **Add builder code** to all orders for rebates
