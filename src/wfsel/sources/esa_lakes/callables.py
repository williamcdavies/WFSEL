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
from wfsel.types import (
    Direction,
    Edge,
)


def apply_season_function(
    observations_series: pd.Series[float],
    season_function: Callable[[], tuple[int, int] | None],
) -> Season | None:
    """
    Construct a season with a season function.

    Parameters
    ----------
    observations_series : pd.Series[float]
        The observations series
    season_function : Callable[[], tuple[int, int]  |  None]
        The season function

    Returns
    -------
    Season | None
        A season, or None if the season function fails
    """
    season_function_result = season_function()

    if season_function_result is None:
        return None

    first, last = season_function_result

    return Season(
        observations_series=observations_series,
        first=first,
        last=last,
    )


def season_function_sliding_window(
    distinct_labels_series: pd.Series[int],
    *,
    window_width: int,
    window_trigger: int,
    window_edge: Edge,
) -> tuple[int, int] | None:
    """
    Season function: sliding window.

    Parameters
    ----------
    distinct_labels_series : pd.Series[int]
        The distinct labels series
    window_width : int
        The window width
    window_trigger : int
        The window trigger
    window_edge : Edge
        The window edge

    Returns
    -------
    tuple[int, int] | None
        A (first, last) pair, or None if no valid pair was found
    """

    def _compute_extent(
        direction: Direction,
    ) -> int | None:
        indices = range(
            window_trigger - 1,
            len(distinct_labels_series),
        )

        if direction == "reverse":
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

    first = _compute_extent("forward")
    last = _compute_extent("reverse")

    if first is None or last is None:
        return None

    return first, last


def season_function_interest(
    season: Season,
    *,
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
