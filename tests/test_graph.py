import unittest
from atlasflow.graph import DependencyGraph, GraphError
from atlasflow.models import Task

class GraphTests(unittest.TestCase):
    def test_topological_order(self):
        graph = DependencyGraph([
            Task("a", lambda: 1),
            Task("b", lambda a: a, dependencies=["a"]),
        ])
        self.assertEqual(graph.topological_order(), ["a", "b"])

    def test_cycle_is_rejected(self):
        with self.assertRaises(GraphError):
            DependencyGraph([
                Task("a", lambda b: b, dependencies=["b"]),
                Task("b", lambda a: a, dependencies=["a"]),
            ]).topological_order()
