"""
Filename: wfsel.utils.pandas_utils.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from typing import Any

# Related Third-party Imports
import pandas as pd


def build_mask_from_index_series(
    index_series: pd.Series[int],
    start: int,
    stop: int,
) -> pd.Series[int]:
    """
    Build a mask from a series of indices.

    Parameters
    ----------
    index_series : pd.Series[int]
        The index series
    start : int
        The start of the range index, inclusive
    stop : int
        The stop of the range index, exclusive

    Returns
    -------
    pd.Series[int]
        A mask series
    """
    indices = pd.RangeIndex(
        start,
        stop
    )
    mask = pd.Series(
        0,
        indices
    )

    mask.loc[index_series] = 1

    return mask


def filter_dataframe_by_index(
    dataframe: pd.DataFrame,
    index_name: str,
    index_values: list[Any],
) -> pd.DataFrame:
    """
    Filter a dataframe by a list of index values.

    Parameters
    ----------
    dataframe : pd.DataFrame
        The dataframe
    index_name : str
        The index name
    index_values : list[Any]
        The list of index values

    Returns
    -------
    pd.DataFrame
        A dataframe
    """
    return dataframe[dataframe.index.get_level_values(index_name).isin(index_values)]


def filter_dataframe_by_values(
    dataframe: pd.DataFrame,
    column_name: str,
    column_values: list[Any],
) -> pd.DataFrame:
    """
    Filter a dataframe by a list of column values.

    Parameters
    ----------
    dataframe : pd.DataFrame
        The dataframe
    column_name : str
        The column name
    column_values : list[Any]
        The list of column values

    Returns
    -------
    pd.DataFrame
        A dataframe
    """
    return dataframe[dataframe[column_name].isin(column_values)]
