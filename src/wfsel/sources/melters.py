"""
Filename: wfsel.sources.melters.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import pandas as pd


def melt_counts_of_distinct_start_days_by_year_dataframe(
    counts_of_distinct_start_days_by_year_dataframe: pd.DataFrame,
) -> pd.DataFrame:
    """
    Unpivot a counts of distinct start days by year dataframe from wide
    format to long format (columns=[<index>, "year",
    "count_of_distinct_start_days"]).

    Parameters
    ----------
    counts_of_distinct_start_days_by_year_dataframe : pd.DataFrame
        The counts of distinct start days by year dataframe

    Returns
    -------
    pd.DataFrame
        An unpivoted counts of distinct start days by year dataframe
    """
    return (
        counts_of_distinct_start_days_by_year_dataframe
        .rename(columns=int)
        .melt(
            var_name="year",
            value_name="count_of_distinct_start_days",
            ignore_index=False,
        )
        .reset_index()
    )
