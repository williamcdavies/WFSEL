"""
Filename: wfsel.math.computers.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import pandas as pd


def compute_quantiles(
    series: pd.Series[float],
    levels: list[float],
) -> list[float]:
    """
    Compute a list of quantiles.

    Parameters
    ----------
    series : pd.Series[float]
        The series
    levels : list[float]
        The list of levels

    Returns
    -------
    list[float]
        A list of quantiles
    """
    return [
        float(series.quantile(level))
        for level
        in levels
    ]
