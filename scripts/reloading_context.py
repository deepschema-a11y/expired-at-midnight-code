"""reloading_context.py - an SSL context that picks up a renewed certificate."""
import os
import ssl

class ReloadingContext:
    def __init__(self, cert, key):
        self.cert, self.key, self.stamp = cert, key, None
        self.context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        self.refresh()

    def refresh(self):
        stamp = os.stat(self.cert).st_mtime_ns
        if stamp != self.stamp:
            self.context.load_cert_chain(self.cert, self.key)
            self.stamp = stamp
            return True
        return False
