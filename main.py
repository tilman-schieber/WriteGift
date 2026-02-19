#!/usr/bin/env python3
"""Generate multiple-choice quiz questions about number system conversions in Moodle GIFT format.

Output files are written to the gift/ directory and can be imported directly
into Moodle via Question bank > Import > GIFT format.

Usage:
    python main.py                          # generate all default question types
    python main.py --type bin2dec dec2bin    # generate specific types only
    python main.py --count 20               # override question count
    python main.py --list                   # show available question types
"""

import argparse
import os

from generators import REGISTRY, DEFAULTS


def list_generators() -> None:
    """Print a table of all available question generators."""
    print(f"{'Name':<15} {'Default count':<15} {'Description'}")
    print("-" * 60)
    for name, cls in REGISTRY.items():
        default = DEFAULTS.get(name, "disabled")
        print(f"{name:<15} {str(default):<15} {cls.description}")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate Moodle GIFT quiz questions about number system conversions.",
    )
    parser.add_argument(
        "--list",
        action="store_true",
        help="List all available question types and exit.",
    )
    parser.add_argument(
        "--type",
        nargs="+",
        metavar="NAME",
        help=f"Question types to generate. Choices: {', '.join(REGISTRY.keys())}. "
        f"Default: all enabled types.",
    )
    parser.add_argument(
        "--count",
        type=int,
        default=None,
        help="Number of questions per type (overrides per-type defaults).",
    )
    args = parser.parse_args()

    if args.list:
        list_generators()
        return

    # Determine which generators to run
    if args.type:
        for name in args.type:
            if name not in REGISTRY:
                parser.error(
                    f"Unknown generator '{name}'. Use --list to see available types."
                )
        selected = {name: args.count or DEFAULTS.get(name, 40) for name in args.type}
    else:
        selected = {name: args.count or count for name, count in DEFAULTS.items()}

    # Ensure output directory exists
    os.makedirs("gift", exist_ok=True)

    # Run generators
    for name, count in selected.items():
        cls = REGISTRY[name]
        gen = cls(count=count)
        questions = gen.generate()
        print(f"{name}: generated {len(questions)} questions -> {gen.output_file}")


if __name__ == "__main__":
    main()
