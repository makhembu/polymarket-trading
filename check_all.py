import requests, json

# Try different endpoints to find positions
address = '0xa6df11728228ef522bf4bc0728416652807b0095'

# Try positions endpoint
print("=== Positions ===")
r1 = requests.get('https://data-api.polymarket.com/positions', params={'user': address, 'limit': 20})
print('Status:', r1.status_code)
print(r1.text[:1000])

print("\n=== Activity ===")  
r2 = requests.get('https://data-api.polymarket.com/activity', params={'user': address, 'limit': 10})
print('Status:', r2.status_code)
print(r2.text[:1000])

print("\n=== Orders ===")
headers = {'API_KEY': '019dcae2-284d-74d7-b9f9-6a8c55582434'}
r3 = requests.get('https://clob.polymarket.com/data/orders', headers=headers)
print('Status:', r3.status_code)
print(r3.text[:1000])