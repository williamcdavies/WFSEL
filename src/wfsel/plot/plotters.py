"""
Filename: wfsel.plot.plotters.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from typing import Any

# Related Third-party Imports
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import cm
from matplotlib.axes import Axes

# Local Application/Library Specific Imports
from wfsel.plot.computers import compute_gaussian_kde


def plot_gaussian_kde_2d(
    axes: Axes,
    *,
    series: pd.Series,
    **kwargs: Any,
) -> None:
    """
    Plot a gaussian KDE onto axes.

    Parameters
    ----------
    axes : Axes
        The axes
    series : pd.Series[float]
        The series
    **kwargs : Any
        Additional keyword arguments passed to axes.plot
    """
    x_values, y_values = compute_gaussian_kde(series)

    axes.plot(
        x_values,
        y_values,
        **kwargs,
    )


def plot_gaussian_kde_3d(
    axes: Axes,
    *,
    series: pd.Series,
    z_values: pd.Series[float],
    **kwargs: Any,
) -> None:
    """
    Plot a gaussian KDE onto axes.

    Parameters
    ----------
    axes : Axes
        The axes
    series : pd.Series[float]
        The series
    z_values : pd.Series[float]
        The z-values
    **kwargs : Any
        Additional keyword arguments passed to axes.plot
    """
    x_values, y_values = compute_gaussian_kde(series)

    axes.plot(
        x_values,
        y_values,
        zs=z_values,
        zdir="y",
        **kwargs,
    )


def plot_colorbar(
    axes: Axes,
    *,
    colour_map: mcolors.Colormap,
    value_min: int,
    value_max: int,
    **kwargs: Any,
) -> None:
    """
    Plot a colorbar onto axes.

    Parameters
    ----------
    axes : Axes
        The axes
    colour_map : mcolors.Colormap
        The colour map
    value_min : int
        The value minimum
    value_max : int
        The value maximum
    **kwargs : Any
        Additional keyword arguments passed to plt.colorbar
    """
    colour_normalisation = mcolors.Normalize(
        vmin=value_min,
        vmax=value_max,
    )
    scalar_mappable = cm.ScalarMappable(
        cmap=colour_map,
        norm=colour_normalisation,
    )

    ticks = range(
        value_min,
        value_max + 1,
        value_max - 1,
    )

    plt.colorbar(
        scalar_mappable,
        ax=axes,
        ticks=ticks,
        **kwargs,
    )
