"""
Filename: wfsel.sources.noaa_hms.enumerators.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from enum import IntEnum


class NOAAHMSDensity(IntEnum):  # noqa: D101
    NA = 0
    LIGHT = 1
    MEDIUM = 2
    HEAVY = 3
