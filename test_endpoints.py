import urllib.request, urllib.error, json, ssl

# Try different providers/endpoints
endpoints = [
    ("https://opencode.ai/zen/v1/chat/completions", "opencode zen"),
    ("https://opencode.ai/go/v1/chat/completions", "opencode go"),
]

key = "sk-gdt6Eujjouk4JygAw1B6umASXMIOlfn4bcuapqu7Vp4lsXOJCgDBapxftivTW9GK"

for url, name in endpoints:
    print(f"\nTesting {name}: {url}")
    
    payload = json.dumps({
        "model": "big-pickle",
        "messages": [{"role": "user", "content": "hi"}],
        "max_tokens": 5
    }).encode("utf-8")

    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    req = urllib.request.Request(url, data=payload, headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    }, method="POST")

    try:
        with urllib.request.urlopen(req, timeout=15, context=ctx) as resp:
            data = json.loads(resp.read())
            print(f"  OK: {data.get('choices', [{}])[0].get('message', {}).get('content', '')[:30]}")
    except urllib.error.HTTPError as e:
        print(f"  HTTP {e.code}: {e.read().decode()[:100]}")
    except Exception as e:
        print(f"  Error: {e}")