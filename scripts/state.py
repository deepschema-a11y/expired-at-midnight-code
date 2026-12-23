"""state.py - remembers issued certificates so a failed deploy does not reissue."""
import json
import os
from pathlib import Path

class Store:
    def __init__(self, path):
        self.path = Path(path)
        self.data = json.loads(self.path.read_text()) if self.path.exists() else {}

    def pending(self, name):
        return self.data.get(name)

    def save(self, name, value):
        self.data[name] = value
        self._write()

    def done(self, name):
        self.data.pop(name, None)
        self._write()

    def _write(self):
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.data))
        os.replace(tmp, self.path)
