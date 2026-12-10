"""One-line SOL/USD call for tomorrow.

Anchor (10 Dec 2026): SOL near $60.66, intraday $59.94-$63.27,
weak weekly trend. The call stays near spot with a small drift.
"""


def main() -> None:
    spot = 60.66
    drift = 0.28
    target = spot + drift
    invalidation = 59.94  # today's intraday low
    print(
        f"SOL closes tomorrow, 11 December, at ${target:.2f} as bids "
        "defending the $60 round number force late shorts to cover "
        "into thin afternoon liquidity, invalidated by a sustained "
        f"break below ${invalidation:.2f}."
    )


if __name__ == "__main__":
    main()
