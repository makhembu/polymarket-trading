import sys,json
data = json.load(sys.stdin)
for m in data:
    if 'netanyahu' in m['question'].lower():
        print(f"{m['question']}")
        print(f"https://polymarket.com/event/{m['slug']}")
        print()
