"""An in-memory stand-in for the database: rows are dicts, records are objects."""

from types import SimpleNamespace

CUSTOMERS = {
    1: {"id": 1, "name": "Ada Lovelace", "emailAddress": "ADA@EXAMPLE.COM", "crm_id": 4421,
        "plan": "enterprise", "stripe_id": "cus_ada"},
    2: {"id": 2, "name": "Alan Turing", "emailAddress": "alan@example.com", "crm_id": 7,
        "plan": "starter", "phone": "+1 617 555 0100"},
}


def customer_row(customer_id):
    return dict(CUSTOMERS[customer_id])


def customer_record(customer_id):
    row = customer_row(customer_id)
    row["email"] = row.pop("emailAddress")
    return SimpleNamespace(**{"phone": None, **row})
