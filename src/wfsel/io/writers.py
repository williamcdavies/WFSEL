"""
Filename: wfsel.io.writers.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from pathlib import Path

# Related Third-party Imports
import pandas as pd
from matplotlib.figure import Figure


def to_csv(
    dataframe: pd.DataFrame,
    output_file_path: Path,
) -> None:
    """
    Write a dataframe to a .csv file.

    Parameters
    ----------
    dataframe : pd.DataFrame
        The dataframe
    output_file_path : Path
        The output file path
    """
    dataframe.to_csv(output_file_path)


def to_svg(
    figure: Figure,
    output_file_path: Path,
) -> None:
    """
    Write a figure to a .svg file.

    Parameters
    ----------
    figure : Figure
        The figure
    output_file_path : Path
        The output file path
    """
    figure.savefig(
        output_file_path,
        format="svg",
        bbox_inches="tight",
    )


def to_png(
    figure: Figure,
    output_file_path: Path,
) -> None:
    """
    Write a figure to a .png file.

    Parameters
    ----------
    figure : Figure
        The figure
    output_file_path : Path
        The output file path
    """
    figure.savefig(
        output_file_path,
        format="png",
        bbox_inches="tight",
    )
