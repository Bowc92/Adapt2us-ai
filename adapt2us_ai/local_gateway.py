"""Opt-in, loopback-only OpenAI-compatible inference. Legacy core is untouched."""
import ipaddress
import json
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler, ProxyHandler

DEFAULT_ENDPOINTS = {
    "lemonade": "http://127.0.0.1:13305/v1",
    "llama.cpp": "http://127.0.0.1:8080/v1",
    "vllm": "http://127.0.0.1:8000/v1",
    "ollama": "http://127.0.0.1:11434/v1",
}
MAX_BYTES = 2_000_000

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def endpoint(provider, base_url=None):
    if provider not in DEFAULT_ENDPOINTS:
        raise ValueError("Unknown local provider; no remote fallback")
    u = urlsplit(base_url or DEFAULT_ENDPOINTS[provider])
    if u.scheme != "http" or u.username or u.password or u.query or u.fragment:
        raise ValueError("Only plain HTTP literal loopback endpoints are allowed")
    try:
        if not ipaddress.ip_address(u.hostname or "").is_loopback:
            raise ValueError("Not loopback")
        if not u.port:
            raise ValueError("Explicit port required")
    except ValueError as exc:
        raise ValueError("Explicit literal loopback host and port required") from exc
    if u.path.rstrip("/") not in ("/v1", "/api/v1"):
        raise ValueError("Unsupported API path")
    return u.geturl().rstrip("/") + "/chat/completions"

def chat(provider, model, messages, *, base_url=None, max_tokens=512, transport=None):
    """Text-only v1 pilot; no tools or model downloads; no execution."""
    url = endpoint(provider, base_url)
    if not isinstance(model, str) or not 1 <= len(model.strip()) <= 128:
        raise ValueError("Invalid model")
    if type(max_tokens) is not int or not 1 <= max_tokens <= 4096:
        raise ValueError("Invalid output budget")
    if not isinstance(messages, list) or not 1 <= len(messages) <= 64:
        raise ValueError("Invalid message list")
    clean = []
    for m in messages:
        if not isinstance(m, dict) or set(m) != {"role", "content"}:
            raise ValueError("Text messages only")
        if m["role"] not in ("system", "user", "assistant") or not isinstance(m["content"], str):
            raise ValueError("Invalid message")
        clean.append(dict(m))
    if sum(len(m["content"]) for m in clean) > 64000:
        raise ValueError("Input exceeds pilot budget")
    payload = {"model": model, "messages": clean, "max_tokens": max_tokens, "stream": False}
    if transport is None:
        req = Request(url, data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
        with build_opener(ProxyHandler({}), NoRedirect()).open(req, timeout=60) as response:
            raw = response.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError("Response too large")
        result = json.loads(raw)
    else:
        result = transport(url, payload)
    message = result["choices"][0]["message"]
    if not isinstance(message.get("content"), str) or message.get("tool_calls") or message.get("function_call"):
        raise ValueError("Unexpected or executable model response")
    return {"content": message["content"], "provider": provider, "model": model, "execution": "none"}
