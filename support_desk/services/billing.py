"""A customer's plan, for the agent's sidebar next to a ticket."""

from support_desk import db
from support_desk.integrations.stripe_billing import fetch_customer


def _price_label(price):
    # Stripe gives amounts in cents as a decimal string, e.g. "4999.5"; drop fractions of a cent.
    whole_cents = int(price.unit_amount_decimal)
    return f"${whole_cents / 100:,.2f}/{price.recurring.interval}"


def billing_summary(customer_id):
    stripe_id = db.customer_row(customer_id).get("stripe_id")
    if not stripe_id:
        return {"stripe_id": None, "notes": {}, "subscriptions": []}
    customer = fetch_customer(stripe_id)
    subscriptions = []
    for subscription in customer.subscriptions.data:
        item = subscription["items"]["data"][0]
        subscriptions.append({
            "id": subscription.id,
            "status": subscription.status,
            "renews": not getattr(subscription, "cancel_at_period_end", False),
            "price": _price_label(item["price"]),
            "seats": getattr(item, "quantity", 1),
        })
    # Metadata keys starting with "_" are internal (set by the finance team's scripts).
    notes = {key: value for key, value in customer.metadata.to_dict().items() if not key.startswith("_")}
    return {"stripe_id": customer.id, "notes": notes, "subscriptions": subscriptions}
