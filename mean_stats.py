"""Shared bootstrap summaries for repeated benchmark observations."""

from __future__ import annotations

import random


def bootstrap_mean_ci(
    values: list[float], seed: int, draws: int = 10_000
) -> tuple[float, float] | None:
    """Return a percentile 95% bootstrap confidence interval for the mean."""
    if not values:
        return None
    if len(values) == 1:
        value = float(values[0])
        return value, value

    rng = random.Random(seed)
    count = len(values)
    means = sorted(
        sum(rng.choices(values, k=count)) / count for _ in range(draws)
    )
    lower = max(0, int(draws * 0.025))
    upper = min(draws - 1, int(draws * 0.975))
    return means[lower], means[upper]
