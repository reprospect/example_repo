"""Study trapezoidal-rule error for the integral of sin(x) on [0, pi]."""

from math import pi, sin
from typing import Callable


def trapezoidal_rule(
    function: Callable[[float], float],
    left: float,
    right: float,
    intervals: int,
) -> float:
    """Approximate an integral with the composite trapezoidal rule."""
    step = (right - left) / intervals
    interior_sum = sum(function(left + index * step) for index in range(1, intervals))
    return step * (
        0.5 * function(left) + interior_sum + 0.5 * function(right)
    )


exact_value = 2.0
interval_counts = (8, 16, 32, 64)

print("intervals  approximation  absolute error")
for count in interval_counts:
    approximation = trapezoidal_rule(sin, 0.0, pi, count)
    error = abs(approximation - exact_value)
    print(f"{count:9d}  {approximation:13.8f}  {error:14.2e}")
