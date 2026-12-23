"""webhook_errors.py - turns a TLS delivery error into a message for the customer."""
import ssl

def explain(error):
    if isinstance(error, ssl.SSLCertVerificationError):
        reason = getattr(error, "verify_message", "") or "verification failed"
        return f"Your endpoint's certificate was rejected: {reason}."
    if isinstance(error, ssl.SSLError):
        return "The TLS handshake with your endpoint failed."
    return "Your endpoint could not be reached."
