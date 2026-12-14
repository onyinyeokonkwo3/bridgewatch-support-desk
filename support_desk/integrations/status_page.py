"""Is a vendor having an incident? (Statuspage-style JSON.)"""

from support_desk.integrations.http import make_client


def vendor_status(url, **client_options):
    with make_client(**client_options) as client:
        data = client.get(url).json()
    indicator = data.get("status", {}).get("indicator", "unknown")
    return {"operational": indicator == "none", "indicator": indicator}
