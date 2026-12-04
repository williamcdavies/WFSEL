"""
Filename: wfsel.math.enumerators.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from enum import StrEnum


class RejectionDirection(StrEnum):
    NONE = "none"
    HI = "hi"
    LO = "lo"


class Statistic(StrEnum):
    MEAN = "mean"
    STD = "std"
