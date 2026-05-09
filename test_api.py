import urllib.request, urllib.error, json, ssl

url = "https://opencode.ai/zen/v1/chat/completions"
key = "sk-gdt6Eujjouk4JygAw1B6umASXMIOlfn4bcuapqu7Vp4lsXOJCgDBapxftivTW9GK"

payload = json.dumps({"model": "big-pickle", "messages": [{"role": "user", "content": "hi"}], "max_tokens": 10}).encode()

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req = urllib.request.Request(url, data=payload, headers={
    "Authorization": f"Bearer {key}",
    "Content-Type": "application/json"
}, method="POST")

try:
    with urllib.request.urlopen(req, timeout=60, context=ctx) as resp:
        print(resp.read().decode())
except urllib.error.HTTPError as e:
    print(f"HTTP Error: {e.code} {e.reason}")
    print(e.read().decode())
except Exception as e:
    print(f"Error: {e}")