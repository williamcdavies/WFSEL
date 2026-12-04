"""
Filename: wfsel.math.enumerators.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from enum import StrEnum


class RejectionDirection(StrEnum):  # noqa: D101
    NONE = "none"
    HI = "hi"
    LO = "lo"


class Statistic(StrEnum):  # noqa: D101
    MEAN = "mean"
    STD = "std"
