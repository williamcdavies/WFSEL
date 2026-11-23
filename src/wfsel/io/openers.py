"""
Filename: wfsel.io.openers.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from pathlib import Path
from typing import TextIO


def open_file_in_read_mode(
    file_path: Path,
) -> TextIO:
    """
    Open a file in read mode.

    Parameters
    ----------
    file_path : Path
        The file path

    Returns
    -------
    TextIO
        A file object
    """
    return file_path.open("r")


def open_file_in_write_mode(
    file_path: Path,
) -> TextIO:
    """
    Open a file in write mode.

    Parameters
    ----------
    file_path : Path
        The file path

    Returns
    -------
    TextIO
        A file object
    """
    return file_path.open("w")


def open_file_in_append_mode(
    file_path: Path,
) -> TextIO:
    """
    Open a file in append mode.

    Parameters
    ----------
    file_path : Path
        The file path

    Returns
    -------
    TextIO
        A file object
    """
    return file_path.open("a")
