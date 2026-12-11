import sys
import unittest
from pathlib import Path


if __name__ == "__main__":
    qa_dir = Path(__file__).resolve().parent
    unittest.main(
        module=None,
        argv=[sys.argv[0], "discover", "-s", str(qa_dir), *sys.argv[1:]],
    )
