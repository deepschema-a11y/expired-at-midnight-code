"""key_perms.py - reports private key files readable or writable by others."""
import os
import stat
import sys

def is_private_key(path):
    try:
        with open(path, "rb") as f:
            return b"PRIVATE KEY-----" in f.read(4096)
    except OSError:
        return False

def loose(mode):
    return bool(mode & (stat.S_IRWXO | stat.S_IWGRP))

def scan(root):
    for folder, _, files in os.walk(root):
        for name in files:
            path = os.path.join(folder, name)
            if os.path.isfile(path) and is_private_key(path):
                mode = os.stat(path).st_mode
                if loose(mode):
                    yield path, stat.filemode(mode)

if __name__ == "__main__":
    for path, mode in scan(sys.argv[1] if len(sys.argv) > 1 else "/etc"):
        print(mode, path)
