"""
Filename: wfsel.sources.umn_lakes.comprehenders.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from pathlib import Path

# Related Third-party Imports
import pandas as pd

# Local Application/Library Specific Imports
from wfsel.sources.umn_lakes.readers import read_umn_lakes_product_tsv
from wfsel.sources.umn_lakes.expanders import expand_umn_lakes_product_dataframe_by_time


def comprehend_umn_lakes_product_dataframes(
    umn_lakes_product_paths: list[Path],
) -> list[pd.DataFrame]:
    """
    Comprehend a list of product dataframes from a list of product
    paths.

    Parameters
    ----------
    umn_lakes_product_paths : list[Path]
        The list of product paths

    Returns
    -------
    list[pd.DataFrame]
        A list of product dataframes
    """
    return [
        read_umn_lakes_product_tsv(umn_lakes_product_path)
        for umn_lakes_product_path
        in umn_lakes_product_paths
    ]


def comprehend_umns_lakes_product_dataframes_expanded_by_time(
    umn_lakes_product_dataframes: list[pd.DataFrame],
) -> list [pd.DataFrame]:
    """
    Comprehend a list of expanded product dataframes from a list of
    product dataframes

    Parameters
    ----------
    umn_lakes_product_dataframes : list[pd.DataFrame]
        The list of product dataframes

    Returns
    -------
    list [pd.DataFrame]
        A list of expanded product dataframes
    """
    return [
        expand_umn_lakes_product_dataframe_by_time(umn_lakes_product_dataframe)
        for umn_lakes_product_dataframe
        in umn_lakes_product_dataframes
    ]
