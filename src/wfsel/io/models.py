"""
Filename: wfsel.io.models.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from dataclasses import dataclass

# Local Application/Library Specific Imports
from wfsel.time.utils import timestamp


@dataclass(kw_only=True)
class CompletedProcessLog:
    """Encapsulate the result of a completed process."""

    args: list[str]
    returncode: int
    stdout: str
    stderr: str

    def __str__(self) -> str:
        """
        Return a string representation of a completed process log.

        Returns
        -------
        str
            A string representation of a completed process log
        """
        return (
            f"{timestamp()}\n"
            f"args:       {self.args}\n"
            f"returncode: {self.returncode}\n"
            f"stdout:     {self.stdout}\n"
            f"stderr:     {self.stderr}\n"
        )
