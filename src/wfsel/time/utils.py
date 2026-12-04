"""
Filename: wfsel.time.utils.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from datetime import UTC
from datetime import datetime


def timestamp() -> str:
    """
    Return the current time.

    Returns
    -------
    str
        A string representation of the current time
    """
    return datetime.now(tz=UTC).isoformat()
