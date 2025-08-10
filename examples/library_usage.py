#!/usr/bin/env python3
"""Example showing how to use py_demo as a library."""


# Import py_demo as a library
from py_demo.pkg2.work import Work


def main():
    """Demonstrate using py_demo as a library."""
    print("Using py_demo as a library")
    print("=" * 30)

    # Create a Work instance
    work = Work()

    # Test the test_add method
    numbers = [(3, 5), (10, 20), (-5, 15)]

    for a, b in numbers:
        result = work.test_add(a, b)
        print(f"{a} + {b} = {result}")


if __name__ == "__main__":
    main()
