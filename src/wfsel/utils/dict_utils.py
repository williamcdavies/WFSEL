"""
Filename: wfsel.utils.dict_utils.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from typing import Any


def keys_are_equivalent(
    *dicts: dict[Any, Any],
) -> bool:
    """
    Validate the key equivalence of dictionaries.

    Parameters
    ----------
    *dicts : dict[Any, Any]
        The dictionaries

    Returns
    -------
    bool
        True if all keys sets are equivalent, False otherwise
    """
    frozensets = [
        frozenset(d.keys())
        for d
        in dicts
    ]

    return len(set(frozensets)) == 1
