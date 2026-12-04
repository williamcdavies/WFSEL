"""
Filename: wfsel.plot.setters.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import geopandas as gpd
from matplotlib.axes import Axes


def set_axes_limits_to_geodataframe_total_bounds(
    axes: Axes,
    geodataframe: gpd.GeoDataFrame,
    *,
    padding: float = 1,
) -> None:
    """
    Set the axis limits to the total bounds of a geodataframe.

    Parameters
    ----------
    axes : Axes
        The axes
    geodataframe : gpd.GeoDataFrame
        The geodataframe
    padding : float, optional
        The padding, by default 1
    """
    min_x, min_y, max_x, max_y = geodataframe.total_bounds

    axes.set_xlim(
        min_x - padding,
        max_x + padding,
    )
    axes.set_ylim(
        min_y - padding,
        max_y + padding,
    )
