"""wait_for_txt.py - waits until every authoritative server has the TXT value."""
import time

def all_have(value, servers, lookup, name):
    return bool(servers) and all(value in lookup(server, name) for server in servers)

def wait(value, servers, lookup, name, timeout=300, pause=10,
         clock=time.monotonic, sleep=time.sleep):
    end = clock() + timeout
    while clock() < end:
        if all_have(value, servers, lookup, name):
            return True
        sleep(pause)
    return False

def dig_lookup(server, name):
    import subprocess
    out = subprocess.run(["dig", "+short", "TXT", name, "@" + server],
                         capture_output=True, text=True, timeout=15).stdout
    return [line.strip().strip('"') for line in out.splitlines()]
