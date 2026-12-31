#!/usr/bin/env python3
"""<What the script computes, in one line.>

Inputs:  <arguments and files, with units>
Output:  <what is printed to stdout, with units>
Example: python3 <name>.py <arguments>
Tested:  <YYYY-MM-DD: input or run path -> expected output, tolerance>  (one line per test)
"""
import sys

USAGE = "usage: <name>.py <arguments>"


def fail(message):
    """Say what is wrong and how to fix it, then exit non-zero."""
    sys.exit(f"error: {message}")


def main(argv):
    if len(argv) != 1:  # set to the number of arguments the script takes
        fail(USAGE)
    # parse argv, compute, print the result, then delete the next line
    fail("not implemented")


if __name__ == "__main__":
    main(sys.argv[1:])
