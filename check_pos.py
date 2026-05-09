import requests, json

url = 'https://data-api.polymarket.com/positions'
params = {'user': '0xa6df11728228ef522bf4bc0728416652807b0095', 'limit': 20}

try:
    r = requests.get(url, params=params)
    print('Status:', r.status_code)
    data = r.json()
    print(json.dumps(data, indent=2)[:2000])
except Exception as e:
    print('Error:', e)