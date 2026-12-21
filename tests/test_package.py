"""Smoke tests for the installable package."""

import importlib
import unittest


class PackageSmokeTests(unittest.TestCase):
    def test_package_can_be_imported(self) -> None:
        package = importlib.import_module("flowchart_diagram")

        self.assertEqual(package.__name__, "flowchart_diagram")
        self.assertTrue(package.__file__)


if __name__ == "__main__":
    unittest.main()
