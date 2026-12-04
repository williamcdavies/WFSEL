"""
Filename: wfsel.sources.umn_lakes.enumerators.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from enum import IntEnum
from enum import StrEnum


class UMNLakesField(StrEnum):  # noqa: D101
    A4 = "2m0iA4"
    CL = "2m0iCL"
    SD = "2m0iSD"


class UMNLakesGlobPattern(StrEnum):  # noqa: D101
    A4 = "**/*A4.tsv"
    CL = "**/*CL.tsv"
    SD = "**/*SD.tsv"


class UMNLakesFilenamePart(IntEnum):  # noqa: D101
    SENSOR = 0
    STATE = 1
    YEAR = 2
    FIELD = 3


class UMNLakesColumnName(StrEnum):  # noqa: D101
    FIELD = "Field"
    DATE = "Date"
    UNMLKNUM = "unmlknum"
    AVERAGE = "Average"
    RMSD = "RMSD"
    V25P = "v25%"
    V50P = "v50%"
    V75P = "v75%"
    MIN = "Min"
    MAX = "Max"
    N_WATER = "N_Water"
    FRAC_VALID = "Frac_Valid"
    FRAC_LAND = "Frac_Land"
    GEOM_TYPE = "Geom_Type"


class UMNLakesColumnNameTime(StrEnum):  # noqa: D101
    YEAR = "_year"
    DAY_OF_YEAR = "_day_of_year"
