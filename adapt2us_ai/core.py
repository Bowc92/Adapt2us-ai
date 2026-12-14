"""Local-first model routing foundation. No paid or remote fallback."""
import json
from urllib.request import Request, build_opener, HTTPRedirectHandler

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def local_transport(payload):
    request = Request("http://127.0.0.1:8000/api/v1/chat/completions",
                      data=json.dumps(payload).encode(), headers={"Content-Type":"application/json"}, method="POST")
    with build_opener(NoRedirect()).open(request, timeout=60) as response:
        data = response.read(1_000_001)
        if len(data) > 1_000_000:
            raise ValueError("Response too large")
        return json.loads(data)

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
