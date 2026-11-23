"""
Filename: wfsel.math.types.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from typing import Literal

type RejectionDirection = Literal[
    "none",
    "hi",
    "lo",
]
type Scale = Literal[
    "linear",
    "log",
]
