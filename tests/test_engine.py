import unittest
from atlasflow import Pipeline, Task

class EngineTests(unittest.TestCase):
    def test_dependency_order(self):
        seen = []
        p = Pipeline()
        p.add(Task("first", lambda: seen.append("first") or 2))
        p.add(Task("second", lambda first: seen.append("second") or first + 3,
                   dependencies=["first"]))
        result = p.run()
        self.assertTrue(result.succeeded)
        self.assertEqual(seen, ["first", "second"])
        self.assertEqual(result.records["second"].result, 5)

    def test_failed_dependency_skips_child(self):
        p = Pipeline()
        p.add(Task("broken", lambda: 1 / 0))
        p.add(Task("child", lambda broken: broken, dependencies=["broken"]))
        result = p.run()
        self.assertEqual(result.records["child"].status.value, "skipped")
        self.assertFalse(result.succeeded)
