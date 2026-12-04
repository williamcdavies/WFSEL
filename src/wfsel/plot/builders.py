"""
Filename: wfsel.plot.builders.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from collections.abc import Callable
from typing import Any

# Related Third-party Imports
import matplotlib.pyplot as plt
from matplotlib.axes import Axes
from matplotlib.figure import Figure

# Local Application/Library Specific Imports
from wfsel.plot.literals import MATPLOTLIB_DEFAULT_PADDING


def build_figure(
    n_rows: int,
    n_columns: int,
    plotter_functions: list[Callable[[Axes], None]],
    decorator_functions: list[Callable[[Axes], None]],
    *,
    padding: float = MATPLOTLIB_DEFAULT_PADDING,
    vertical_padding: float | None = None,
    horizontal_padding: float | None = None,
    **kwargs: Any,
) -> Figure:
    """
    Build a figure.

    Parameters
    ----------
    n_rows : int
        The number of rows
    n_columns : int
        The number of columns
    plotter_functions : list[Callable[[Axes], None]]
        The list of plotter functions
    decorator_functions : list[Callable[[Axes], None]]
        The list of decorator functions
    padding : float, optional
        The padding, by default MATPLOTLIB_DEFAULT_PADDING
    vertical_padding : float | None, optional
        The vertical padding, by default None
    horizontal_padding : float | None, optional
        The horizontal padding, by default None

    Returns
    -------
    Figure
        A figure
    """
    figure, axes = plt.subplots(
        n_rows,
        n_columns,
        squeeze=False,
        **kwargs,
    )

    axes_flattened = axes.flatten()

    for (
        ax,
        plotter_function,
        decorator_function,
    ) in zip(
        axes_flattened,
        plotter_functions,
        decorator_functions,
        strict=True,
    ):
        plotter_function(ax)
        decorator_function(ax)

    figure.tight_layout(
        pad=padding,
        h_pad=vertical_padding,
        w_pad=horizontal_padding,
    )

    return figure
