"""
Filename: wfsel.sources.esa_lakes.callables.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from collections.abc import Callable

# Related Third-party Imports
import pandas as pd

# Local Application/Library Specific Imports
from wfsel.sources.esa_lakes.models import Season
from wfsel.emumerators import IterationDirection


def season_function_sliding_window(
    distinct_labels_series: pd.Series[int],
    *,
    window_width: int = 7,
    window_trigger: int = 3,
    window_edge: str = "left",
) -> tuple[int, int] | None:
    """
    Season function: sliding window.

    Parameters
    ----------
    distinct_labels_series : pd.Series[int]
        The distinct labels series
    window_width : int, optional
        The window width, by default 7
    window_trigger : int, optional
        The window trigger, by default 3
    window_edge : str, optional
        The window edge, by default "left"

    Returns
    -------
    tuple[int, int] | None
        A (first, last) pair, or None if no valid pair was found

    Raises
    ------
    ValueError
        If window_edge is not in ["left", "right"]
    """

    def _compute_extent(
        iteration_direction: IterationDirection,
    ) -> int | None:
        indices = range(window_trigger - 1, len(distinct_labels_series))

        if iteration_direction == IterationDirection.REVERSE:
            indices = reversed(indices)

        for i in indices:
            left = distinct_labels_series.iloc[i - (window_trigger - 1)]
            right = distinct_labels_series.iloc[i]

            if right - left < window_width:
                match window_edge:
                    case "left":
                        return left
                    case "right":
                        return right
                    case _:
                        message = f'expected edge to be in ["left", "right"]: got {window_edge}'

                        raise ValueError(message)

        return None

    first = _compute_extent(IterationDirection.FORWARD)
    last = _compute_extent(IterationDirection.REVERSE)

    if first is None or last is None:
        return None

    return first, last


def season_function_interest(
    season: Season,
    lookback: int,
    lookahead: int,
) -> tuple[int, int] | None:
    """
    Season function: interest.

    Parameters
    ----------
    season : Season
        The season
    lookback : int
        The lookback
    lookahead : int
        The lookahead

    Returns
    -------
    tuple[int, int] | None
        A (first, last) pair, or None if no valid pair was found
    """
    first = season.first - lookback
    last = season.first + lookahead

    if (
        first < season.observations_series.index[0]
        or last > season.observations_series.index[-1]
    ):
        return None

    return first, last
