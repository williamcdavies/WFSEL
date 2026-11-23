"""
Filename: wfsel.sources.umn_lakes.expanders.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import pandas as pd

# Local Application/Library Specific Imports
from wfsel.sources.umn_lakes.literals import UMN_LAKES_PRODUCT_COLUMN_NAME_DATE
from wfsel.time.literals import DATE_FORMAT_YYYYMMDD


def expand_umn_lakes_product_dataframe(
    umn_lakes_product_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Expand a UMN Lakes product dataframe with columns "_timestamp".

    Parameters
    ----------
    umn_lakes_product_dataframe : pd.DataFrame
        The UMN Lakes product dataframe

    Returns
    -------
    pd.DataFrame
        A UMN Lakes product dataframe
    """
    dataframe = umn_lakes_product_dataframe.copy()
    
    timestamp_series = pd.to_datetime(
        dataframe[UMN_LAKES_PRODUCT_COLUMN_NAME_DATE],
        format=DATE_FORMAT_YYYYMMDD
    )

    dataframe["_timestamp"] = timestamp_series
    dataframe["_year"] = timestamp_series.dt.year
    dataframe["_month"] = timestamp_series.dt.month
    dataframe["_day"] = timestamp_series.dt.day
    dataframe["_doy"] = timestamp_series.dt.day_of_year

    return dataframe