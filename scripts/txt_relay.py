"""txt_relay.py - the authorization rule for a service that publishes challenge records."""
import hmac
import re

VALUE = re.compile(r"^[A-Za-z0-9_-]{43}$")

def allowed(clients, client_id, token, name, value):
    entry = clients.get(client_id)
    if not entry or not hmac.compare_digest(entry["token"], token):
        return False
    if not VALUE.match(value):
        return False
    return name.lower().rstrip(".") in entry["names"]
