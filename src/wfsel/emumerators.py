"""
Filename: wfsel.enumerators.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from enum import StrEnum


class IterationDirection(StrEnum):  # noqa: D101
    FORWARD = "forward"
    REVERSE = "reverse"
