import sys,json
data = json.load(sys.stdin)
for m in data:
    q = m['question']
    if 'netanyahu' in q.lower() and 'prime minister' in q.lower():
        print(q)
        print(f"https://polymarket.com/event/{m['slug']}")
        print()
