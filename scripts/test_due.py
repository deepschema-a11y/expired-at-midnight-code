"""test_due.py - tests for renewal timing. Run with: python3 test_due.py"""
import unittest
from datetime import datetime, timedelta, timezone

def due(not_before, not_after, now, fraction=2 / 3):
    return now >= not_before + (not_after - not_before) * fraction

class DueTests(unittest.TestCase):
    start = datetime(2027, 4, 1, tzinfo=timezone.utc)

    def check(self, life, age):
        return due(self.start, self.start + timedelta(days=life),
                   self.start + timedelta(days=age))

    def test_fresh_certificate_is_left_alone(self):
        for life in (200, 100, 47, 6):
            self.assertFalse(self.check(life, life * 0.5))

    def test_due_after_two_thirds(self):
        for life in (200, 100, 47, 6):
            self.assertTrue(self.check(life, life * 0.7))

    def test_expired_is_due(self):
        self.assertTrue(self.check(47, 60))

if __name__ == "__main__":
    unittest.main()
