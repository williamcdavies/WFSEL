"""
Filename: wfsel.sources.esa_lakes.models.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from collections.abc import Callable
from dataclasses import dataclass

# Related Third-party Imports
import pandas as pd


@dataclass(kw_only=True)
class Season:
    """Encapsulate a season."""

    observations_series: pd.Series[float]
    first: int
    last: int

    def __post_init__(
        self,
    ) -> None:
        """
        Perform post-initialisation checks.

        Raises
        ------
        ValueError
            If the index of the observations series is not [1,
            len(observations series)]
        ValueError
            If first is not in [1, len(observations series)]
        ValueError
            If last is not in [1, len(observations series)]
        ValueError
            If first is greater than last
        """
        actual = self.observations_series.index
        expected = pd.RangeIndex(1, len(self.observations_series) + 1)

        if not actual.equals(expected):
            message = f"expected index to be [1, {len(self.observations_series)}]: got {actual.tolist()}"

            raise ValueError(message)

        if self.first not in actual:
            message = f"expected first ({self.first}) to be in [1, {len(self.observations_series)}]"

            raise ValueError(message)

        if self.last not in actual:
            message = f"expected last ({self.last}) to be in [1, {len(self.observations_series)}]"

            raise ValueError(message)

        if self.first > self.last:
            message = f"expected first ({self.first}) to be less than or equal to last ({self.last})"

            raise ValueError(message)

    @classmethod
    def from_season_function(
        cls,
        observations_series: pd.Series[float],
        season_function: Callable[[], tuple[int, int] | None],
    ) -> Season | None:
        """
        Construct a Season from a season function.

        Parameters
        ----------
        observations_series : pd.Series[float]
            The observations series
        season_function : Callable[[], tuple[int, int]  |  None]
            The season function

        Returns
        -------
        Season | None
            A Season, or None if construction fails
        """
        result = season_function()

        if result is None:
            return None

        first, last = result

        return cls(
            observations_series=observations_series,
            first=first,
            last=last,
        )


@dataclass(kw_only=True)
class ESALakesVariable:
    """Encapsulate an ESA Lakes variable."""

    var_id: str
    long_name: str
    units: str


ESA_LAKES_VARIABLES = {
    "lake_surface_water_temperature": ESALakesVariable(
        var_id="lake_surface_water_temperature",
        long_name="Lake Surface Skin Temperature",
        units="K",
    ),
}
