"""Tests of the reconstructed example using synthetic inputs."""
import importlib.util
from pathlib import Path
import unittest
spec = importlib.util.spec_from_file_location("example", Path(__file__).resolve().parents[1] / "examples/reconstructed/example.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
class ExampleTests(unittest.TestCase):
    def test_behaviour(self):
        self.assertEqual(m.decode(m.encode(bytes(range(256)))), bytes(range(256)))
        self.assertEqual(m.decode([]), b"")
        with self.assertRaises(ValueError): m.decode([1])
        with self.assertRaises(ValueError): m.decode([2]*8)
if __name__ == "__main__":
    unittest.main()
