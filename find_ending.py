import requests, json
from datetime import datetime, timedelta

url = 'https://gamma-api.polymarket.com/markets'
params = {'limit': 300, 'closed': False}
r = requests.get(url, params=params)
markets = r.json()

now = datetime.now()

# Find markets ending soon (within 7 days)
resolving = []
for m in markets:
    try:
        end = m.get('endDate', '')
        if end:
            # Parse the date - it might be just a date or full ISO
            if 'T' in end:
                end_dt = datetime.fromisoformat(end.replace('Z', '+00:00'))
            else:
                end_dt = datetime.strptime(end[:10], '%Y-%m-%d')
            
            days_left = (end_dt - now).days
            
            if 0 <= days_left <= 10:
                prices = m.get('outcomePrices', '[]')
                if prices and prices != '[]':
                    price_list = json.loads(prices)
                    vol = m.get('volumeNum', 0)
                    resolving.append({
                        'question': m['question'],
                        'end': end[:10],
                        'days': days_left,
                        'vol': vol,
                        'yes': price_list[0],
                        'no': price_list[1],
                        'slug': m.get('slug', '')
                    })
    except Exception as e:
        pass

resolving.sort(key=lambda x: x['days'])

print(f"Found {len(resolving)} markets ending within 10 days\n")
for m in resolving[:30]:
    print(f"{m['end']} ({m['days']} days) | {m['question'][:55]}")
    print(f"  Vol: ${m['vol']/1000:.0f}k | Yes:{m['yes']} No:{m['no']}")
    print()