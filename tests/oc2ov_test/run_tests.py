#!/usr/bin/env python3
"""

"""

import argparse
import sys
import unittest

from utils.logger import setup_logger


def get_test_suite(test_type: str = None):
    """
    
    """
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()

    if test_type == "p0":
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_write"))
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_crud"))
        suite.addTests(loader.loadTestsFromName("tests.p0.test_context_engine"))
    elif test_type == "v2":
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_v2_full_suite"))
    else:
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_write"))
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_crud"))
        suite.addTests(loader.loadTestsFromName("tests.p0.test_context_engine"))
        suite.addTests(loader.loadTestsFromName("tests.p0.test_memory_v2_full_suite"))

    return suite


def main():
    parser = argparse.ArgumentParser(description="OpenClaw - OpenViking ")
    parser.add_argument(
        "--type",
        "-t",
        choices=["all", "p0", "v2"],
        default="all",
        help=": all(), p0(P0), v2(V2)",
    )
    parser.add_argument(
        "--test",
        "-s",
        help=", : tests.p0.test_memory_write.TestMemoryWriteGroupA",
    )
    parser.add_argument("--verbose", "-v", action="store_true", help="")

    args = parser.parse_args()

    setup_logger()

    if args.test:
        suite = unittest.TestSuite()
        suite.addTests(unittest.TestLoader().loadTestsFromName(args.test))
    else:
        suite = get_test_suite(args.type)

    verbosity = 2 if args.verbose else 1
    runner = unittest.TextTestRunner(verbosity=verbosity)
    result = runner.run(suite)

    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
