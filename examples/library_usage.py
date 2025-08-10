#!/usr/bin/env python3
"""Example showing how to use uv_typer_demo as a library."""


# Import uv_typer_demo as a library
from uv_typer_demo.pkg2.work import Work


def main():
    """Demonstrate using uv_typer_demo as a library."""
    print("Using uv_typer_demo as a library")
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
