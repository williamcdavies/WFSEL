"""
Filename: wfsel.geo.arguments.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from argparse import ArgumentParser

# Local Application/Library Specific Imports
from wfsel.geo.literals import TWO_LETTER_STATE_AND_POSSESSION_ABBREVIATIONS


def add_argument_stusps(
    parser: ArgumentParser,
) -> None:
    """
    Add a "stusps" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "-s",
        "--stusps",
        nargs="+",
        default="MN",
        type=str,
        choices=TWO_LETTER_STATE_AND_POSSESSION_ABBREVIATIONS.keys(),
    )
