# Polymarket Trading Journal

**MY MEMORY VAULT** - I use this to track all sessions, trades, and wallet state.

Welcome to your trading journal. This vault tracks your Polymarket prediction market trades.

---

## Quick Links

### 📝 Templates
- [[templates/trade-note.md|Trade Note]] - For individual trades
- [[templates/daily-review.md|Daily Review]] - End of day summary

### 📅 Sessions
- [[sessions/2026-04-26.md|April 26, 2026]] - First session

### 💰 Wallet
- [[templates/wallet-tracker.md|Wallet Tracker]] - Track portfolio & P&L

---

## How to Use

### Recording a Trade
1. Create new note from `trade-note.md` template
2. Fill in market details
3. Add reasoning
4. Update after resolution

### Daily Review
1. Use `daily-review.md` template
2. Note all opportunities checked
3. Record all trades taken
4. Reflect on what worked

---

## Tag Reference
- `#polymarket` - General Polymarket topics
- `#trade` - Individual trade notes
- `#session` - Session summaries
- `#missed` - Missed opportunities
- `#won` - Winning trades
- `#lost` - Losing trades
- `#lesson` - Important learnings

---

## Performance Stats
*(Auto-updated via dataview)*

| Metric | Value |
|--------|-------|
| Total Trades | 0 |
| Win Rate | - |
| Total PnL | $0 |

---

## Wallet Tracking

Your Polymarket wallet can be tracked via API:

```bash
python wallet_tracker.py <YOUR_WALLET_ADDRESS>
```

Use the `wallet-tracker.md` template to record your:
- Wallet address
- USDC/ETH balances
- Open positions
- P&L history

---

*Vault last updated: April 2026*

---

## AI MEMORY NOTE

**How I use this vault:**

1. Read `sessions/2026-04-26.md` first to get context
2. Check `wallet-tracker.md` for current balance/positions  
3. Update templates when we execute trades
4. Use CLI commands for live data

**Quick check before each session:**
```bash
python trading/orchestrator.py
```
```bash
polymarket.exe data value 0xa6df11728228ef522bf4bc0728416652807b0095
polymarket.exe events list --active true --limit 5
```