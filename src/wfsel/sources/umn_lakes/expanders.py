"""
Filename: wfsel.sources.umn_lakes.expanders.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import pandas as pd

# Local Application/Library Specific Imports
from wfsel.sources.umn_lakes.enumerators import UMNLakesColumnName
from wfsel.sources.umn_lakes.enumerators import UMNLakesColumnNameTime
from wfsel.time.literals import DATE_FORMAT_YMD


def expand_umn_lakes_product_dataframe_by_time(
    umn_lakes_product_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Expand a UMN Lakes product dataframe with columns "_year" and
    "_day_of_year".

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
        dataframe[UMNLakesColumnName.DATE],
        format=DATE_FORMAT_YMD,
    )

    dataframe[UMNLakesColumnNameTime.YEAR] = timestamp_series.dt.year
    dataframe[UMNLakesColumnNameTime.DAY_OF_YEAR] = timestamp_series.dt.day_of_year

    return dataframe
