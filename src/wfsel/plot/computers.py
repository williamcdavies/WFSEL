"""
Filename: wfsel.plot.computers.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import numpy as np
import pandas as pd
from scipy.stats import gaussian_kde


def compute_gaussian_kde(
    series: pd.Series[float],
) -> tuple[pd.Series[float], pd.Series[float]]:
    """
    Compute a gaussian KDE.

    Parameters
    ----------
    series : pd.Series[float]
        The series

    Returns
    -------
    tuple[pd.Series[float], pd.Series[float]]
        A tuple of x- and y-values
    """
    series_cleaned = series.dropna()
    series_cleaned_min = series_cleaned.min()
    series_cleaned_max = series_cleaned.max()

    fit = gaussian_kde(series_cleaned)

    x_values_raw = np.linspace(
        series_cleaned_min,
        series_cleaned_max,
    )
    y_values_raw = fit(x_values_raw)

    x_values = pd.Series(x_values_raw)
    y_values = pd.Series(y_values_raw)

    return x_values, y_values
