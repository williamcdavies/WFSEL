"""
Filename: wfsel.math.arguments.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from argparse import ArgumentParser


def add_argument_n_harmonics(
    parser: ArgumentParser,
) -> None:
    """
    Add a "n-harmonics" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "--n-harmonics",
        default=2,
        type=int,
    )


def add_argument_hants_rejection_direction(
    parser: ArgumentParser,
) -> None:
    """
    Add a "hants-rejection-direction" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "--hants-rejection-direction",
        default="none",
        type=str,
    )


def add_argument_hants_rejection_threshold(
    parser: ArgumentParser,
) -> None:
    """
    Add a "hants-rejection-threshold" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "--hants-rejection-threshold",
        default=3,
        type=float,
    )


def add_argument_max_iterations(
    parser: ArgumentParser,
) -> None:
    """
    Add a "max-iterations" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "--max-iterations",
        default=5,
        type=int,
    )


def add_argument_min_iterations(
    parser: ArgumentParser,
) -> None:
    """
    Add a "min-iterations" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "--min-iterations",
        default=5,
        type=int,
    )


def add_argument_scale(
    parser: ArgumentParser,
) -> None:
    """
    Add a "scale" argument to a parser.

    Parameters
    ----------
    parser : ArgumentParser
        The parser
    """
    parser.add_argument(
        "-s",
        "--scale",
        default="linear",
        type=str,
    )
