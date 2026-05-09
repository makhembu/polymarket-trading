# POLYMARKET AI TRADING ORCHESTRATOR - 1000% UPGRADE PROMPT

## Context

I have a Polymarket trading agent that scans markets, researches news, analyzes wallet behavior, and generates trading recommendations. It works but is primitive.

**Current State:**
- Uses DuckDuckGo scraper for news
- Hardcoded mock data for markets/wallets
- Basic edge scoring with Big Pickle LLM
- No real API integration
- No actual trade execution
- Last run: April 27, 2026 (6 days ago)

**My Setup:**
- Wallet: `0xa6df11728228ef522bf4bc0728416652807b0095`
- Budget: ~$5
- Location: Kenya (UTC+3)
- Python environment ready

---

## YOUR MISSION

Research and rebuild this orchestrator into a **production-grade AI trading system**. Make it 1000% better.

### Research Required

1. **Polymarket Official API** - Study deeply:
   - https://docs.polymarket.com/ (start here)
   - https://docs.polymarket.com/builders/overview
   - https://docs.polymarket.com/api-reference/introduction
   - https://docs.polymarket.com/market-data/overview
   - https://docs.polymarket.com/trading/orders/create
   - https://docs.polymarket.com/trading/orders/attribution
   - https://docs.polymarket.com/concepts/prices-orderbook
   - https://docs.polymarket.com/market-makers/overview
   - https://docs.polymarket.com/market-makers/liquidity-rewards
   - https://docs.polymarket.com/market-makers/maker-rebates

2. **AI Trading Strategies** - Research online:
   - Prediction market arbitrage strategies
   - Statistical arbitrage in binary markets
   - Kelly criterion for position sizing
   - Market making strategies for prediction markets
   - News-based alpha in prediction markets
   - Smart money following strategies
   - Mean reversion in political markets
   - Event-driven trading strategies
   - How Renaissance Technologies / Jane Street / Quant firms approach prediction markets

3. **Polymarket-Specific Alpha**:
   - How top Polymarket traders make money
   - Common mispricing patterns
   - Resolution arbitrage opportunities
   - Time decay strategies
   - Liquidity provision rewards
   - Builder program fee rebates

---

## Deliverables

### 1. ARCHITECTURE REDESIGN

Propose a new modular architecture:

```
polymarket-ai/
├── core/
│   ├── api_client.py          # Official Polymarket API (Gamma + CLOB + Data)
│   ├── order_manager.py       # Order lifecycle, heartbeat, cancellation
│   ├── portfolio_tracker.py   # Real-time P&L, positions, risk
│   └── config.py              # API keys, wallet, risk params
│
├── data/
│   ├── market_scraper.py      # Real market data from Gamma API
│   ├── news_engine.py         # Multi-source news (Reuters, AP, Twitter, RSS)
│   ├── wallet_intel.py        # Real wallet tracking via Data API
│   └── price_history.py       # Historical price data for backtesting
│
├── strategies/
│   ├── edge_scorer.py         # ML-enhanced scoring (not just LLM)
│   ├── kelly_sizing.py        # Optimal position sizing
│   ├── arbitrage_detector.py  # Cross-market arbitrage
│   ├── mean_reversion.py      # Statistical mean reversion
│   ├── news_momentum.py       # News-driven momentum strategies
│   ├── smart_money.py         # Wallet copy strategies
│   ├── market_maker.py        # Liquidity provision strategies
│   └── resolver.py            # Resolution date arbitrage
│
├── ai/
│   ├── llm_researcher.py      # Deep research agent
│   ├── signal_combiner.py     # Ensemble of all signals
│   └── risk_assessor.py       # AI risk evaluation
│
├── execution/
│   ├── order_executor.py      # Real trade execution via CLOB
│   ├── slippage_checker.py    # Pre-trade slippage analysis
│   └── heartbeat.py           # Keep session alive
│
├── analytics/
│   ├── backtester.py          # Strategy backtesting
│   ├── performance.py         # Sharpe, Sortino, max drawdown
│   └── journal.py             # Auto-trade journaling
│
├── dashboard/
│   └── streamlit_app.py       # Real-time dashboard
│
├── tests/
│   ├── test_api.py
│   ├── test_strategies.py
│   └── test_execution.py
│
├── .env
├── requirements.txt
├── run.py                     # Main orchestrator
└── README.md
```

### 2. API INTEGRATION

Replace all mock data with **real Polymarket API calls**:

```python
# Gamma API (public, no auth)
GET https://gamma-api.polymarket.com/events?active=true&limit=100
GET https://gamma-api.polymarket.com/markets?category=sports
GET https://gamma-api.polymarket.com/public-search?q=election

# CLOB API (public endpoints)
GET https://clob.polymarket.com/book?token_id=0x123
GET https://clob.polymarket.com/midpoint?token_id=0x123
GET https://clob.polymarket.com/prices-history?token_id=0x123&start=...&end=...

# Data API (public)
GET https://data-api.polymarket.com/positions?user=0xa6df...
GET https://data-api.polymarket.com/trades?market=0x...
GET https://data-api.polymarket.com/holders?market=0x...
GET https://data-api.polymarket.com/value?user=0xa6df...
```

Use the official Python SDK: `py-clob-client-v2`

### 3. TRADING STRATEGIES TO IMPLEMENT

Research and implement these strategies:

#### A. News Momentum Strategy
- Monitor breaking news via RSS + Twitter API + news APIs
- Compare news sentiment vs market odds
- Trade when news isn't priced in (15min-4hr lag)
- Exit when odds converge to news

#### B. Resolution Arbitrage
- Find markets where end_date passed but still trading
- These often resolve predictably
- Buy heavily discounted certain outcomes

#### C. Smart Money Following
- Track top 50 wallets by win rate + volume
- Identify their positions in real-time
- Copy trades with 5-15min lag (they move markets)
- Weight by wallet's historical accuracy per category

#### D. Market Making / Liquidity Provision
- Provide liquidity on both sides of spread
- Earn maker rebates + liquidity rewards
- Auto-rebalance when inventory skewed
- Use post-only orders to guarantee maker status

#### E. Mean Reversion
- Political markets often overreact to news
- Identify overextended odds (>80% or <20%)
- Fade extremes when news doesn't justify

#### F. Cross-Market Arbitrage
- Related markets with inconsistent odds
- E.g., "Trump wins election" vs "Republican wins election"
- Hedge or arbitrage pricing discrepancies

#### G. Time Decay Strategies
- Buy deep OTM outcomes in markets ending soon
- 1-2¢ "lottery tickets" that resolve 10-20% sometimes
- Small positions, high frequency

#### H. Event-Driven
- Markets tied to scheduled events (Fed decisions, earnings)
- Pre-event positioning based on analysis
- Post-event resolution trades

### 4. EDGE SCORING 2.0

Replace basic LLM scoring with **ensemble approach**:

```python
edge_score = (
    news_signal_strength    * 0.20 +   # NLP sentiment analysis
    price_divergence        * 0.20 +   # News vs market disagreement
    smart_money_alignment   * 0.15 +   # Top wallets positioned same way
    time_decay_factor       * 0.10 +   # Days to resolution
    liquidity_score         * 0.10 +   # Can exit cleanly
    historical_accuracy     * 0.10 +   # Similar setups backtested
    kelly_optimal           * 0.10 +   # Position sizing signal
    maker_rebate_edge       * 0.05     # Fee rebate as edge
)
```

### 5. POSITION SIZING

Implement **Kelly Criterion** with fractional betting:

```python
def kelly_fraction(win_probability, win_loss_ratio):
    k = win_probability - ((1 - win_probability) / win_loss_ratio)
    return k * 0.25  # Quarter-Kelly for safety

def position_size(edge_score, bankroll, max_position_pct=0.30):
    base_size = bankroll * edge_score * 0.25  # Quarter-Kelly
    return min(base_size, bankroll * max_position_pct)
```

### 6. RISK MANAGEMENT

Implement proper risk controls:

```python
RISK_LIMITS = {
    "max_positions_open": 3,
    "max_per_position": 0.30,      # 30% of bankroll
    "max_daily_trades": 5,
    "max_daily_loss": 0.20,        # Stop trading after 20% loss
    "min_edge_to_trade": 0.65,
    "max_concentration_single_market": 0.50,
    "stop_loss_pct": 0.50,         # Exit at 50% loss on position
    "take_profit_pct": 0.80,       # Take profit at 80% gain
}
```

### 7. TRADE EXECUTION

Implement real execution with:

- **Builder code attribution** for fee rebates
- **Post-only orders** to earn maker rebates
- **Heartbeat management** to keep orders alive
- **Slippage checking** before execution
- **Order cancellation** when thesis breaks
- **Gasless transactions** via Relayer

### 8. BACKTESTING FRAMEWORK

Build a backtester:

```python
# Load historical prices
prices = load_price_history(market_id, days=90)

# Run strategy on historical data
results = backtest_strategy(
    strategy=NewsMomentumStrategy(),
    prices=prices,
    initial_capital=5.00,
    transaction_costs=0.02  # 2% Polymarket fee
)

# Output metrics
print(f"Sharpe: {results.sharpe}")
print(f"Max Drawdown: {results.max_drawdown}")
print(f"Win Rate: {results.win_rate}")
print(f"Total Return: {results.total_return}")
```

### 9. DASHBOARD

Build a Streamlit dashboard showing:

- Real-time portfolio value
- Open positions with P&L
- Market scanning results
- Strategy signals (top 10 opportunities)
- Recent trades + performance
- Wallet analytics
- Risk metrics

### 10. TRADING JOURNAL

Auto-generate trade journal entries:

```markdown
## Trade #47 - 2026-05-03 14:32

**Market:** Will the Fed cut rates in May 2026?
**Side:** YES @ 0.42
**Size:** $1.50
**Edge Score:** 0.78
**Strategy:** News Momentum

**Signal:**
- Reuters: "Fed officials signal dovish pivot" (14:15)
- Market odds: 42% → should be 55%+
- Top wallets: 7/10 positioned YES
- Historical accuracy: 68% on similar setups

**Outcome:** [Auto-updated on resolution]
**P&L:** +$2.07 (resolved YES at $1.00)
**Lesson:** [Auto-generated from outcome]
```

---

## SPECIFIC IMPROVEMENTS TO MAKE

### News Engine (currently DuckDuckGo scraper)

Replace with:
- Reuters API / RSS feeds
- Associated Press API
- Twitter/X API for real-time breaking news
- Google News RSS
- Reddit RSS for retail sentiment
- Telegram channel monitoring (if available)

### Market Discovery (currently hardcoded)

Replace with:
- Real Gamma API calls
- Filter by: volume > $100k, liquidity > $1k, ending < 30 days
- Tag-based discovery (sports, politics, crypto)
- Anomaly detection for unusual volume spikes

### Wallet Intelligence (currently mock data)

Replace with:
- Real Data API calls to get top traders
- Track their positions via `/positions` endpoint
- Calculate win rates per category
- Auto-follow their new positions

### Scoring Engine (currently basic LLM)

Replace with:
- Ensemble of multiple signals
- Backtested historical accuracy
- Real-time news sentiment analysis
- Order book imbalance detection
- Smart money flow analysis

### Execution (currently none)

Implement:
- Real CLOB API integration
- Order placement with builder code
- Heartbeat management
- Auto-cancellation on thesis break
- Position monitoring
- Profit-taking automation

---

## CODING STANDARDS

- Type hints everywhere
- Comprehensive error handling
- Logging to file + console
- Environment variable config
- Unit tests for all strategies
- Integration tests for API calls
- Rate limit handling
- Retry logic with exponential backoff

---

## DELIVERABLE ORDER

1. **First:** Show me your research summary on Polymarket API + AI trading strategies
2. **Second:** Propose the new architecture with module descriptions
3. **Third:** Implement core modules one at a time:
   - API client (Gamma + CLOB + Data)
   - Market discovery
   - News engine
   - Wallet intelligence
   - Edge scorer
   - Position sizing
   - Order executor
   - Dashboard
4. **Fourth:** Add backtesting framework
5. **Fifth:** Write tests
6. **Sixth:** Create setup docs + run instructions

---

## CRITICAL REQUIREMENTS

- **NO MOCK DATA** - Everything must use real Polymarket API
- **NO PLACEHOLDER CODE** - Every function must work
- **TEST AS YOU GO** - Verify each module before moving on
- **DOCUMENT THOROUGHLY** - Explain why, not just what
- **RISK FIRST** - Every trade must pass risk checks
- **LOG EVERYTHING** - Full audit trail for debugging

---

## SUCCESS METRICS

The new system should:

1. Scan 100+ markets in < 30 seconds
2. Generate edge scores for all markets
3. Identify top 5 opportunities with >0.70 score
4. Execute trades automatically (when enabled)
5. Track all positions in real-time
6. Generate daily performance reports
7. Achieve >55% win rate over 100+ trades
8. Sharpe ratio > 1.5
9. Max drawdown < 20%

---

## START NOW

Begin with research. Read all the Polymarket docs. Research AI trading strategies online. Then present your findings and proposed architecture.

Make this the best Polymarket AI trading system possible.
