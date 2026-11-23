"""
Filename: wfsel.plot.arguments.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from argparse import ArgumentParser


def add_argument_dimension(
    parser: ArgumentParser,
) -> None:
    """
    Add a "dimension" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "-d",
        "--dimension",
        default=2,
        type=int,
        choices=[2, 3],
    )


def add_argument_elevation(
    parser: ArgumentParser,
) -> None:
    """
    Add an "elevation" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "-e",
        "--elevation",
        default=45,
        type=float,
    )


def add_argument_azimuth(
    parser: ArgumentParser,
) -> None:
    """
    Add an "azimuth" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "-a",
        "--azimuth",
        default=45,
        type=float,
    )
