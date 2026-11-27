"""End-to-end tests for the two documented configuration examples."""

import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parents[1] / "src"))

from parser import parse_text


EXAMPLES = Path(__file__).parents[1] / "examples"


class ExampleTests(unittest.TestCase):
    """Verify examples from different application domains."""

    def load_example(self, name: str) -> dict[str, object]:
        """Parse one named DSL example and return its first dictionary."""
        source = (EXAMPLES / name).read_text(encoding="utf-8")
        values = parse_text(source)
        self.assertEqual(len(values), 1)
        self.assertIsInstance(values[0], dict)
        return values[0]

    def test_network_example(self) -> None:
        result = self.load_example("network.dsl")
        service = result["service"]
        self.assertEqual(service["port"], 8080.0)
        self.assertEqual(service["backoff"], 16.0)
        self.assertEqual(result["timeout"]["connect"], 1.5)

    def test_school_example(self) -> None:
        result = self.load_example("school.dsl")
        school = result["school"]
        self.assertEqual(school["capacity"], 480.0)
        self.assertEqual(school["lesson"]["break"], 15.0)
        self.assertEqual(result["storage"]["quota_gb"], 256.0)


if __name__ == "__main__":
    unittest.main()
