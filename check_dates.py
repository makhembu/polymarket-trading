import requests, json
from datetime import datetime

url = 'https://gamma-api.polymarket.com/markets'
params = {'limit': 100, 'closed': False}
r = requests.get(url, params=params)
markets = r.json()

now = datetime.now()

# Check dates
dates = []
for m in markets[:50]:
    end = m.get('endDate', '')
    if end:
        try:
            if 'T' in end:
                end_dt = datetime.fromisoformat(end.replace('Z', '+00:00'))
            else:
                end_dt = datetime.strptime(end[:10], '%Y-%m-%d')
            days = (end_dt - now).days
            dates.append((end[:10], days, m['question'][:40]))
        except Exception as e:
            dates.append((end, 999, m['question'][:40]))

dates.sort()
for d, days, q in dates[:30]:
    print(f"{d} ({days:+d} days) | {q}")