"""
Filename: wfsel.sources.umn_lakes.readers.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from pathlib import Path

# Related Third-party Imports
import pandas as pd


def read_umn_lakes_product_tsv(
    umn_lakes_product_path: Path,
) -> pd.DataFrame:
    """
    Read "S2MSI1C_MN_2017_2m0iA4.tsv" (or similar) into a dataframe.

    Parameters
    ----------
    umn_lakes_product_path : Path
        The path to "S2MSI1C_MN_2017_2m0iA4.tsv" (or similar)

    Returns
    -------
    pd.DataFrame
        A UMN Lakes product dataframe
    """
    return pd.read_csv(
        umn_lakes_product_path,
        delimiter="\t",
    )


def read_umn_lakes_counts_of_distinct_start_days_by_year_csv(
    umn_lakes_counts_of_distinct_start_days_by_year_csv_path: Path,
) -> pd.DataFrame:
    """
    Read "umn_lakes_counts_of_distinct_start_days_by_year.csv" (or
    similar) into a dataframe.

    Parameters
    ----------
    umn_lakes_counts_of_distinct_start_days_by_year_csv_path : Path
        The path to
        "umn_lakes_counts_of_distinct_start_days_by_year.csv" (or
        similar)

    Returns
    -------
    pd.DataFrame
        A dataframe
    """
    return pd.read_csv(
        umn_lakes_counts_of_distinct_start_days_by_year_csv_path,
        index_col="umn_lakes_id",
    )


def read_umn_lakes_hylak_field_values_csv(
    umn_lakes_hylak_field_values_csv_path: Path,
) -> pd.DataFrame:
    """
    Read "umn_lakes_hylak_field_values.csv" (or similar) into a
    dataframe.

    Parameters
    ----------
    umn_lakes_hylak_field_values_csv_path : Path
        The path to "umn_lakes_hylak_field_values.csv" (or similar)

    Returns
    -------
    pd.DataFrame
        A dataframe
    """
    return pd.read_csv(
        umn_lakes_hylak_field_values_csv_path,
        index_col="umn_lakes_id",
    )
