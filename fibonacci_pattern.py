"""Generate a Fibonacci-based console pattern for approximately 15 seconds.

The script exposes a small command-line interface so callers can adjust how
long it runs (``--duration``), the maximum number of symbols used per line
(``--width``), and the pause between numbers (``--delay``).
"""
from __future__ import annotations

import argparse
import time


def positive_float(value: str) -> float:
    """Return *value* as a positive float, raising if invalid."""

    parsed = float(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def positive_int(value: str) -> int:
    """Return *value* as a positive integer, raising if invalid."""

    parsed = int(value)
    if parsed <= 0:
        raise argparse.ArgumentTypeError("value must be greater than 0")
    return parsed


def fibonacci_sequence():
    """Yield Fibonacci numbers indefinitely starting from 1, 1, 2, ..."""
    a, b = 0, 1
    while True:
        a, b = b, a + b
        yield a


def main(duration: float = 15.0, pattern_width: int = 60, delay: float = 0.25) -> None:
    """Print a Fibonacci pattern until *duration* seconds have elapsed.

    Args:
        duration: Maximum number of seconds to run.
        pattern_width: Upper bound for the number of symbols in each line.
        delay: Pause between Fibonacci values to keep the output readable.
    """

    start = time.perf_counter()
    sequence = fibonacci_sequence()
    index = 1

    while True:
        elapsed = time.perf_counter() - start
        if elapsed >= duration:
            break

        fib_value = next(sequence)
        # Wrap the Fibonacci number so the pattern remains readable.
        symbol_count = fib_value % pattern_width or pattern_width
        bar = "#" * symbol_count
        print(f"{index:>3}: {bar} ({fib_value})")

        index += 1
        # Short pause keeps the output readable and reduces CPU usage.
        time.sleep(delay)

    total_elapsed = time.perf_counter() - start
    print(f"\nFinished after {total_elapsed:.2f} seconds and {index - 1} numbers.")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments for the Fibonacci pattern script."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--duration",
        type=positive_float,
        default=15.0,
        help="Number of seconds to run before stopping (default: 15).",
    )
    parser.add_argument(
        "--width",
        type=positive_int,
        default=60,
        help="Maximum number of symbols per line before wrapping (default: 60).",
    )
    parser.add_argument(
        "--delay",
        type=positive_float,
        default=0.25,
        help="Pause in seconds between Fibonacci numbers (default: 0.25).",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    main(duration=args.duration, pattern_width=args.width, delay=args.delay)
