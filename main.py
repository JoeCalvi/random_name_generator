#!/usr/bin/env python3
"""Command-line entry point for the random name generator."""

import argparse

from names import generate_names


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate random names.")
    parser.add_argument(
        "-n", "--count",
        type=int,
        default=1,
        help="Number of names to generate (default: 1)",
    )
    args = parser.parse_args()

    if args.count < 1:
        parser.error("count must be at least 1")

    for name in generate_names(args.count):
        print(name)


if __name__ == "__main__":
    main()
