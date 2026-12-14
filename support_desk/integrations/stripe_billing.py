"""Stripe: the one place that talks to the billing API."""

from stripe import StripeClient

from support_desk.config import STRIPE_API_BASE, STRIPE_API_KEY


def make_client():
    options = {"base_addresses": {"api": STRIPE_API_BASE}} if STRIPE_API_BASE else {}
    return StripeClient(STRIPE_API_KEY or "sk_test_unset", **options)


def fetch_customer(stripe_id, client=None):
    """The Stripe customer with their subscriptions (expanded, so one request)."""
    client = client or make_client()
    return client.v1.customers.retrieve(customer=stripe_id, params={"expand": ["subscriptions"]})
