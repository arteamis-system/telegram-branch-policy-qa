import sys
import unittest


if __name__ == "__main__":
    unittest.main(
        module=None,
        argv=[sys.argv[0], "discover", "-s", "qa", *sys.argv[1:]],
    )
