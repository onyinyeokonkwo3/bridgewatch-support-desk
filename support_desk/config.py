"""Settings, read from the environment."""

import os

CHAT_MODEL = os.getenv("CHAT_MODEL", "gpt-4o-mini")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "text-embedding-3-small")

# Options for every outbound HTTP client (vendor status pages, webhooks).
HTTP_CLIENT_OPTIONS = {
    "timeout": float(os.getenv("HTTP_TIMEOUT", "10")),
    "follow_redirects": True,
    # The office network routes outbound traffic through a proxy, when set.
    "proxies": os.getenv("HTTPS_PROXY") or None,
    "headers": {"User-Agent": "support-desk/2.3"},
}

QUEUES = {"billing": "finance", "outage": "engineering", "general": "support"}
