import os
import urllib.request, urllib.error, json, ssl

key = os.environ.get("OPENCODE_API_KEY", "")
print(f"Using key from env: {key[:20]}...")

if not key:
    key = "sk-gdt6Eujjouk4JygAw1B6umASXMIOlfn4bcuapqu7Vp4lsXOJCgDBapxftivTW9GK"
    print("Using hardcoded key")

url = "https://opencode.ai/zen/v1/chat/completions"

payload = json.dumps({
    "model": "big-pickle",
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Say 'OK' if you can read this."}
    ],
    "max_tokens": 10
}).encode("utf-8")

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

req = urllib.request.Request(
    url,
    data=payload,
    headers={
        "Authorization": f"Bearer {key}",
        "Content-Type": "application/json"
    },
    method="POST"
)

print("Making request...")
try:
    with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
        data = json.loads(resp.read())
        content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
        print(f"Success: {content}")
except urllib.error.HTTPError as e:
    body = e.read().decode()
    print(f"HTTP {e.code}: {body}")
except Exception as e:
    print(f"Error: {e}")