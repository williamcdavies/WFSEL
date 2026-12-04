"""
Filename: wfsel.io.models.py
Author: William Chuter-Davies
"""

# Standard Library Imports
import json
from dataclasses import asdict
from dataclasses import dataclass
from typing import TextIO


@dataclass(kw_only=True)
class CompletedProcessLog:
    """Encapsulate the result of a completed process."""

    args: list[str]
    returncode: int
    stdout: str
    stderr: str

    def to_json(self, file_object: TextIO) -> None:
        """
        Write a CompletedProcessLog to a .json file.

        Parameters
        ----------
        file_object : TextIO
            The file object
        """
        json.dump(asdict(self), file_object)
        file_object.write("\n")
        file_object.flush()
