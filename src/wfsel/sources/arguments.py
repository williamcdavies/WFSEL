"""
Filename: wfsel.sources.arguments.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from argparse import ArgumentParser
from pathlib import Path


def add_argument_product_path(
    parser: ArgumentParser,
) -> None:
    """
    Add a "product_path" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "product_path",
        type=Path,
    )


def add_argument_product_directory_path(
    parser: ArgumentParser,
) -> None:
    """
    Add a "product_directory_path" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "product_directory_path",
        type=Path,
    )


def add_argument_counts_of_distinct_start_days_by_year_csv_path(
    parser: ArgumentParser,
) -> None:
    """
    Add a "counts_of_distinct_start_days_by_year_csv_path"
    argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "counts_of_distinct_start_days_by_year_csv_path",
        type=Path,
    )


def add_argument_hylak_field_values_csv_path(
    parser: ArgumentParser,
) -> None:
    """
    Add a "hylak_field_values_csv_path" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "hylak_field_values_csv_path",
        type=Path,
    )
