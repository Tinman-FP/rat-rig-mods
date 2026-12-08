"""Minimal client for a headless SolidCraft MCP server over Streamable HTTP (loopback only)."""
import base64
import json
import urllib.request


class MCP:
    def __init__(self, url, token):
        self.url, self.token, self.sid, self.n = url, token, None, 0
        self.call_raw("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                     "clientInfo": {"name": "guide-render", "version": "1"}})
        self.notify("notifications/initialized")

    def _post(self, payload):
        data = json.dumps(payload).encode()
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
             "Authorization": "Bearer " + self.token}
        if self.sid:
            h["Mcp-Session-Id"] = self.sid
        req = urllib.request.Request(self.url, data=data, headers=h, method="POST")
        with urllib.request.urlopen(req, timeout=3600) as r:
            sid = r.headers.get("Mcp-Session-Id")
            if sid:
                self.sid = sid
            body = r.read().decode()
            ctype = r.headers.get("Content-Type", "")
        if not body.strip():
            return None
        if "text/event-stream" in ctype:
            msgs = [json.loads(l[5:]) for l in body.splitlines() if l.startswith("data:") and l[5:].strip()]
            for m in msgs:
                if "id" in m and m.get("id") == payload.get("id"):
                    return m
            return msgs[-1] if msgs else None
        return json.loads(body)

    def notify(self, method, params=None):
        self._post({"jsonrpc": "2.0", "method": method, "params": params or {}})

    def call_raw(self, method, params):
        self.n += 1
        r = self._post({"jsonrpc": "2.0", "id": self.n, "method": method, "params": params})
        if r is None:
            raise RuntimeError("no reply to " + method)
        if "error" in r:
            raise RuntimeError(json.dumps(r["error"])[:800])
        return r["result"]

    def tool(self, name, args):
        res = self.call_raw("tools/call", {"name": name, "arguments": args})
        if res.get("isError"):
            raise RuntimeError(name + ": " + json.dumps(res.get("content"))[:1200])
        return res

    def text(self, name, args):
        res = self.tool(name, args)
        return "\n".join(c.get("text", "") for c in res.get("content", []) if c.get("type") == "text")

    def png(self, args, path):
        res = self.tool("screenshot", args)
        for c in res.get("content", []):
            if c.get("type") == "image":
                open(path, "wb").write(base64.b64decode(c["data"]))
                return path
        raise RuntimeError("no image in screenshot reply: " + json.dumps(res)[:500])
