import unittest

import ironape


class TestVersion(unittest.TestCase):
    def test_version(self):
        version = ironape.__version__
        print(version)
        self.assertTrue(version.startswith("0"))
