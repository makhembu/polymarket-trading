import urllib.request, urllib.error, json, ssl

url = "https://opencode.ai/zen/v1/chat/completions"
key = "sk-gdt6Eujjouk4JygAw1B6umASXMIOlfn4bcuapqu7Vp4lsXOJCgDBapxftivTW9GK"

payload = json.dumps({"model": "claude-sonnet-4-6", "messages": [{"role": "user", "content": "hi"}], "max_tokens": 10}).encode()
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
req = urllib.request.Request(url, data=payload, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"}, method="POST")
try:
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        print(resp.read().decode())
except urllib.error.HTTPError as e:
    body = e.read().decode()
    print(f"Code: {e.code}")
    print(f"Body: {body}")