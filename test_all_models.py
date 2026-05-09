import urllib.request, urllib.error, json, ssl

key = "sk-gdt6Eujjouk4JygAw1B6umASXMIOlfn4bcuapqu7Vp4lsXOJCgDBapxftivTW9GK"
url = "https://opencode.ai/zen/v1/chat/completions"

models = [
    "big-pickle",
    "claude-sonnet-4-6", 
    "gpt-4o",
    "gpt-4o-mini",
    "claude-opus-4-7",
    "claude-haiku-4-5"
]

# Test each model
for model in models:
    print(f"Testing {model}...")
    
    payload = json.dumps({
        "model": model,
        "messages": [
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

    try:
        with urllib.request.urlopen(req, timeout=30, context=ctx) as resp:
            data = json.loads(resp.read())
            content = data.get("choices", [{}])[0].get("message", {}).get("content", "")
            print(f"  {model}: OK -> {content[:50]}")
    except urllib.error.HTTPError as e:
        body = e.read().decode()
        print(f"  {model}: HTTP {e.code} - {body}")
    except Exception as e:
        print(f"  {model}: ERROR - {e}")