"""Local-first model routing foundation. No paid or remote fallback."""
import json
import os
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def local_request(path, payload=None, *, opener=None):
    """Explicit loopback transport. No proxies, redirects, or remote fallback."""
    port = int(os.environ.get("LEMONADE_PORT", "13305"))
    if not 1 <= port <= 65535:
        raise ValueError("Invalid Lemonade port")
    if path not in ("/models", "/chat/completions"):
        raise ValueError("Unsupported local API operation")
    data = None if payload is None else json.dumps(payload).encode()
    request = Request(f"http://127.0.0.1:{port}/api/v1{path}",
                      data=data, headers={"Content-Type":"application/json",
                      "Accept":"application/json"}, method="GET" if data is None else "POST")
    if key := os.environ.get("LEMONADE_API_KEY"):
        request.add_header("Authorization", "Bearer " + key)
    client = opener if opener is not None else build_opener(ProxyHandler({}), NoRedirect())
    with client.open(request, timeout=60) as response:
        data = response.read(1_000_001)
        if len(data) > 1_000_000:
            raise ValueError("Response too large")
        return json.loads(data)

def local_transport(payload):
    if payload.get("model") not in local_models():
        raise ValueError("Choose a downloaded local chat model; cloud and collection models are disabled")
    return local_request("/chat/completions", payload)

def local_models(transport=local_request):
    result = transport("/models")
    rows = result.get("data") if isinstance(result, dict) else None
    if not isinstance(rows, list):
        raise ValueError("Unexpected model directory")
    return sorted({row["id"] for row in rows
                   if isinstance(row, dict) and isinstance(row.get("id"), str)
                   and 0 < len(row["id"]) <= 128
                   and row.get("downloaded") is True
                   and row.get("recipe") in {"llamacpp", "flm", "ryzenai", "oga"}
                   and not row.get("cloud_provider")
                   and isinstance(row.get("labels"), list) and "chat" in row["labels"]})

def chat(messages, model, *, provider="lemonade", transport=local_transport):
    if provider != "lemonade":
        raise ValueError("Remote provider disabled")
    if not isinstance(model,str) or not model.strip() or len(model)>128:
        raise ValueError("Invalid model")
    if not isinstance(messages,list) or not 1<=len(messages)<=32:
        raise ValueError("Invalid conversation")
    clean=[]
    for m in messages:
        if not isinstance(m,dict) or set(m)!={"role","content"} or m["role"] not in ("user","assistant"):
            raise ValueError("Invalid message")
        if not isinstance(m["content"],str) or not 1<=len(m["content"])<=8000:
            raise ValueError("Invalid message content")
        clean.append(dict(m))
    if sum(len(x["content"]) for x in clean)>32000:
        raise ValueError("Conversation too large")
    result=transport({"model":model,"messages":clean,"max_tokens":512,"stream":False})
    message=result["choices"][0]["message"]
    if not isinstance(message.get("content"),str) or message.get("tool_calls"):
        raise ValueError("Unexpected model response")
    return {"content":message["content"],"provider":"lemonade","execution":"none"}
