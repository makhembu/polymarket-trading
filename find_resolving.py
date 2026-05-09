import requests, json
from datetime import datetime, timedelta

url = 'https://gamma-api.polymarket.com/markets'
params = {'limit': 200, 'closed': False}
r = requests.get(url, params=params)
markets = r.json()

now = datetime.now()
soon = now + timedelta(days=3)

resolving = []
for m in markets:
    try:
        end = m.get('endDate', '')
        if end:
            end_dt = datetime.fromisoformat(end.replace('Z', '+00:00'))
            if end_dt > now and end_dt < soon:
                prices = m.get('outcomePrices', '[]')
                if prices and prices != '[]':
                    price_list = json.loads(prices)
                    vol = m.get('volumeNum', 0)
                    resolving.append({
                        'question': m['question'],
                        'end': end[:10],
                        'vol': vol,
                        'yes': price_list[0],
                        'no': price_list[1],
                        'slug': m.get('slug', ''),
                        'desc': m.get('description', '')[:300]
                    })
    except Exception as e:
        pass

resolving.sort(key=lambda x: x['vol'], reverse=True)

print(f"Found {len(resolving)} markets resolving within 3 days\n")
for m in resolving[:20]:
    print(f"{m['end']} | {m['question'][:60]}")
    print(f"  Vol: ${m['vol']/1000:.0f}k | Yes:{m['yes']} No:{m['no']}")
    print(f"  https://polymarket.com/event/{m['slug']}")
    print()