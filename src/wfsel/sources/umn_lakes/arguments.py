"""
Filename: wfsel.sources.umn_lakes.arguments.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from argparse import ArgumentParser


def add_argument_umn_lakes_id(
    parser: ArgumentParser,
) -> None:
    """
    Add a "umn_lakes_id" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "umn_lakes_id",
        type=str,
    )
