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


def comprehend_umn_lakes_product_dataframe_list(
    umn_lakes_product_tsv_paths: list[Path],
) -> list[pd.DataFrame]:
    """
    Comprehend a list of product dataframes from a list of TSV paths.

    Parameters
    ----------
    umn_lakes_product_tsv_paths : list[Path]
        The list of paths to product TSV files

    Returns
    -------
    list[pd.DataFrame]
        A list of product dataframes
    """
    return [
        read_umn_lakes_product_tsv(umn_lakes_product_tsv_path)
        for umn_lakes_product_tsv_path
        in umn_lakes_product_tsv_paths
    ]
