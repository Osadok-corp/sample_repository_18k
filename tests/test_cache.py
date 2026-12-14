import unittest
from atlasflow.cache import Cache

class CacheTests(unittest.TestCase):
    def test_round_trip(self):
        cache = Cache()
        cache.set("a", 10)
        self.assertEqual(cache.get("a"), 10)

    def test_expired_value_is_a_miss(self):
        import time
        cache = Cache()
        cache.set("a", 10, ttl=0.001)
        time.sleep(0.01)
        self.assertIsNone(cache.get("a"))
