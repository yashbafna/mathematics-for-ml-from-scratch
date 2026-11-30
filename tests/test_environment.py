"""Smoke check for the core numerical dependency."""

import numpy as np


def test_numpy_is_available() -> None:
    """Check that NumPy imports and executes a basic array operation."""
    np.testing.assert_array_equal(np.arange(3) + 1, [1, 2, 3])
