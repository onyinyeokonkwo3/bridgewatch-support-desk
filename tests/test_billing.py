import json

from support_desk.api import billing


def test_a_customer_plan_comes_from_stripe():
    summary = billing(1)
    assert summary["stripe_id"] == "cus_ada"
    assert summary["subscriptions"] == [
        {"id": "sub_1", "status": "active", "renews": False, "price": "$49.99/month", "seats": 3},
    ]


def test_internal_stripe_metadata_is_hidden():
    assert billing(1)["notes"] == {"tier": "enterprise"}


def test_a_customer_without_stripe_has_no_plan():
    assert billing(2) == {"stripe_id": None, "notes": {}, "subscriptions": []}


def test_the_summary_is_plain_json():
    json.dumps(billing(1))
