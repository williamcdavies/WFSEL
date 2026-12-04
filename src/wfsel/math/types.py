"""
Filename: wfsel.math.types.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from collections.abc import Callable

type BasisFunction = Callable[[float], float]
type Basis = list[BasisFunction]
