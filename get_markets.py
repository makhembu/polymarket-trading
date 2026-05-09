import requests, json, sys
url = 'https://gamma-api.polymarket.com/markets'
params = {'limit': 50, 'closed': False}
r = requests.get(url, params=params)
markets = r.json()

sorted_markets = sorted(markets, key=lambda x: x.get('volumeNum', 0), reverse=True)

for m in sorted_markets[:25]:
    prices = m.get('outcomePrices', '[]')
    if prices and prices != '[]':
        try:
            price_list = json.loads(prices)
            vol = m.get('volumeNum', 0)
            if vol > 100000:
                q = m['question'][:65]
                print(f"{q} | Vol: ${vol/1000:.0f}k | Yes:{price_list[0]} No:{price_list[1]}")
        except Exception as e:
            pass