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

# Stripe, for customers' plans. STRIPE_API_BASE points the client somewhere else
# (a local stand-in in the tests); unset, it talks to api.stripe.com.
STRIPE_API_KEY = os.getenv("STRIPE_API_KEY", "")
STRIPE_API_BASE = os.getenv("STRIPE_API_BASE")

# Claude writes the hand-off note when a ticket is escalated to engineering.
# ANTHROPIC_BASE_URL points the client somewhere else (a local stand-in in the tests).
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
ANTHROPIC_BASE_URL = os.getenv("ANTHROPIC_BASE_URL")
NOTE_MODEL = os.getenv("NOTE_MODEL", "claude-haiku-5-5")

QUEUES = {"billing": "finance", "outage": "engineering", "general": "support"}
