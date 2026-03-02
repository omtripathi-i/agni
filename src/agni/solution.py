"""Reference implementation for a submission-ready coding exercise.

The module exposes `summarize_numbers`, plus a CLI-style `main` function.
"""

from __future__ import annotations

from typing import Iterable


def summarize_numbers(values: Iterable[float]) -> dict[str, float]:
    """Return summary statistics for a non-empty iterable of numbers."""
    nums = [float(v) for v in values]
    if not nums:
        raise ValueError("Input must contain at least one number")

    total = sum(nums)
    return {
        "count": float(len(nums)),
        "sum": total,
        "min": min(nums),
        "max": max(nums),
        "avg": total / len(nums),
    }


def format_summary(summary: dict[str, float]) -> str:
    """Format summary values for terminal output."""
    return "\n".join(
        [
            f"count={int(summary['count'])}",
            f"sum={summary['sum']:.0f}" if summary["sum"].is_integer() else f"sum={summary['sum']}",
            f"min={summary['min']:.0f}" if summary["min"].is_integer() else f"min={summary['min']}",
            f"max={summary['max']:.0f}" if summary["max"].is_integer() else f"max={summary['max']}",
            f"avg={summary['avg']:.2f}",
        ]
    )


def main() -> None:
    """Read whitespace-delimited numbers from stdin and print a summary."""
    import sys

    raw = sys.stdin.read().strip()
    if not raw:
        raise SystemExit("Please provide numbers via stdin")

    values = [float(token) for token in raw.split()]
    print(format_summary(summarize_numbers(values)))


if __name__ == "__main__":
    main()
