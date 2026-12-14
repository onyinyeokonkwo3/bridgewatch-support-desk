"""A local stand-in for the OpenAI API, so the tests run offline (also in CI)."""

import base64
import json
import os
import struct
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


def vector(text):
    return [float(len(text) % 7), float(text.count("a")), 1.0]


class FakeOpenAI(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def _json(self, status, payload, headers=None):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        if body.get("model") == "limited":
            error = {"message": "Rate limit reached", "type": "requests", "param": None,
                     "code": "rate_limit_exceeded"}
            return self._json(429, {"error": error}, {"retry-after": "0.01"})
        if self.path.endswith("/chat/completions"):
            if body.get("stream"):
                self.send_response(200)
                self.send_header("content-type", "text/event-stream")
                self.end_headers()
                for part, finish in (("Thanks for reaching out!", None), (" We're on it.", None), (None, "stop")):
                    chunk = {"id": "c1", "object": "chat.completion.chunk", "created": 0, "model": body["model"],
                             "choices": [{"index": 0, "delta": {"content": part} if part else {},
                                          "finish_reason": finish}]}
                    self.wfile.write(f"data: {json.dumps(chunk)}\n\n".encode())
                self.wfile.write(b"data: [DONE]\n\n")
                return None
            text = body["messages"][-1]["content"].lower()
            label = "billing" if "invoice" in text or "charge" in text else "outage" if "down" in text else "general"
            return self._json(200, {
                "id": "c1", "object": "chat.completion", "created": 0, "model": body["model"],
                "choices": [{"index": 0, "finish_reason": "stop",
                             "message": {"role": "assistant", "content": f"Customer needs help.\n{label}"}}],
                "usage": {"prompt_tokens": 30, "completion_tokens": 8, "total_tokens": 38},
            })
        if self.path.endswith("/embeddings"):
            inputs = body["input"] if isinstance(body["input"], list) else [body["input"]]
            vectors = [vector(text) for text in inputs]
            if body.get("encoding_format") == "base64":
                vectors = [base64.b64encode(struct.pack(f"<{len(v)}f", *v)).decode() for v in vectors]
            return self._json(200, {
                "object": "list", "model": body.get("model", "m"),
                "data": [{"object": "embedding", "index": i, "embedding": v} for i, v in enumerate(vectors)],
                "usage": {"prompt_tokens": 1, "total_tokens": 1},
            })
        return self._json(404, {"error": {"message": "unknown path", "type": "invalid_request_error"}})


STRIPE_CUSTOMERS = {
    "cus_ada": {
        "id": "cus_ada", "object": "customer", "email": "ada@example.com",
        "metadata": {"tier": "enterprise", "_finance_sync": "2026-11-30"},
        "subscriptions": {"object": "list", "url": "/v1/customers/cus_ada/subscriptions", "has_more": False,
                          "data": [{
                              "id": "sub_1", "object": "subscription", "status": "active",
                              "cancel_at_period_end": True,
                              "items": {"object": "list", "url": "/v1/subscription_items", "has_more": False,
                                        "data": [{"id": "si_1", "object": "subscription_item", "quantity": 3,
                                                  "price": {"id": "price_1", "object": "price", "currency": "usd",
                                                            "unit_amount_decimal": "4999.5",
                                                            "recurring": {"interval": "month"}}}]},
                          }]},
    },
}


class FakeStripe(BaseHTTPRequestHandler):
    """A local stand-in for the Stripe API: GET /v1/customers/<id>."""

    def log_message(self, *args):
        pass

    def do_GET(self):
        customer = STRIPE_CUSTOMERS.get(self.path.split("?")[0].rsplit("/", 1)[-1])
        status, payload = (200, customer) if customer else (404, {"error": {"type": "invalid_request_error",
                                                                          "message": "No such customer"}})
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class FakeAnthropic(BaseHTTPRequestHandler):
    """A local stand-in for the Anthropic API: POST /v1/messages."""

    requests = []

    def log_message(self, *args):
        pass

    def do_POST(self):
        body = json.loads(self.rfile.read(int(self.headers.get("content-length", 0))) or b"{}")
        FakeAnthropic.requests.append(body)
        if not self.path.endswith("/v1/messages"):
            status, payload = 404, {"type": "error", "error": {"type": "not_found_error", "message": "unknown path"}}
        else:
            customer = body["messages"][-1]["content"].splitlines()[0].removeprefix("Customer: ")
            status, payload = 200, {
                "id": "msg_1", "type": "message", "role": "assistant", "model": body["model"],
                "content": [{"type": "text", "text": f"{customer} reports an outage. Escalating."}],
                "stop_reason": "end_turn", "stop_sequence": None,
                "usage": {"input_tokens": 40, "output_tokens": 9},
            }
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


SERVER = ThreadingHTTPServer(("127.0.0.1", 0), FakeOpenAI)
threading.Thread(target=SERVER.serve_forever, daemon=True).start()
BASE_URL = f"http://127.0.0.1:{SERVER.server_port}/v1"
# Read by openai 1.x and later (OPENAI_BASE_URL) and by 0.x (OPENAI_API_BASE) when it is imported.
os.environ.update(OPENAI_API_KEY="test-key", OPENAI_BASE_URL=BASE_URL, OPENAI_API_BASE=BASE_URL)

STRIPE_SERVER = ThreadingHTTPServer(("127.0.0.1", 0), FakeStripe)
threading.Thread(target=STRIPE_SERVER.serve_forever, daemon=True).start()
# Read by support_desk.config when it is imported.
os.environ.update(STRIPE_API_KEY="sk_test_fake", STRIPE_API_BASE=f"http://127.0.0.1:{STRIPE_SERVER.server_port}")

ANTHROPIC_SERVER = ThreadingHTTPServer(("127.0.0.1", 0), FakeAnthropic)
threading.Thread(target=ANTHROPIC_SERVER.serve_forever, daemon=True).start()
# Read by support_desk.config when it is imported.
os.environ.update(ANTHROPIC_API_KEY="test-key", ANTHROPIC_BASE_URL=f"http://127.0.0.1:{ANTHROPIC_SERVER.server_port}")
