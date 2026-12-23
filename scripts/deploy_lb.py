"""deploy_lb.py - the deploy sequence for any load balancer, with verification.

Implement the four adapter methods for your product.
"""
class Adapter:
    def upload(self, name, chain_pem, key_pem): raise NotImplementedError
    def bind(self, listener, name): raise NotImplementedError
    def save(self): raise NotImplementedError
    def served_fingerprint(self, listener): raise NotImplementedError

def deploy(adapter, listener, name, chain_pem, key_pem, expected_fp, previous):
    adapter.upload(name, chain_pem, key_pem)
    adapter.bind(listener, name)
    if adapter.served_fingerprint(listener) != expected_fp:
        adapter.bind(listener, previous)
        raise RuntimeError(f"{listener}: new certificate not served; rolled back")
    adapter.save()
    return True
