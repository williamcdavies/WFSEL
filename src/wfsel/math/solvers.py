"""
Filename: wfsel.math.solvers.py
Author: William Chuter-Davies
"""

# Standard Library Imports
from typing import assert_never

# Related Third-party Imports
import numpy as np
from numpy.linalg import lstsq

# Local Application/Library Specific Imports
from wfsel.math.enumerators import RejectionDirection


def HANTS(
    X: np.ndarray,
    y: np.ndarray,
    *,
    rejection_direction: RejectionDirection = RejectionDirection.NONE,
    rejection_tolerance: float = 3,
) -> np.ndarray:
    """
    Solve the system y = Xbeta using Harmonic ANalysis of Time Series
    (HANTS).

    Parameters
    ----------
    X : np.ndarray
        The design matrix X
    y : np.ndarray
        The column vector y
    rejection_direction : RejectionDirection, optional
        The rejection direction, by default RejectionDirection.NONE
    rejection_tolerance : float, optional
        The rejection tolerance, by default 3

    Returns
    -------
    np.ndarray
        The column vector beta

    Raises
    ------
    ValueError
        If the dimensionality of X is not 2
    ValueError
        If the dimensionality of y is not 1
    ValueError
        If the length of X is not equal to the length of y
    """
    if X.ndim != 2:
        message = f"expected X.ndim == 2: got X.ndim={X.ndim}"

        raise ValueError(message)

    if y.ndim != 1:
        message = f"expected y.ndim == 1: got y.ndim={y.ndim}"

        raise ValueError(message)

    if len(X) != len(y):
        message = f"expected len(X) == len(y): got len(X)={len(X)}, len(y)={len(y)}"

        raise ValueError(message)

    mask = np.ones(len(y), dtype=bool)

    while True:
        beta, _, rank, _ = lstsq(X[mask], y[mask], rcond=None)

        if rank < X.shape[1]:
            message = f"expected X to have full rank: got rank={rank}, n_rows={X.shape[0]}, n_cols={X.shape[1]}"

            raise np.linalg.LinAlgError(message)

        if rejection_direction == RejectionDirection.NONE:
            break

        residuals = y[mask] - X[mask] @ beta

        match rejection_direction:
            case RejectionDirection.HI:
                outliers = residuals > np.std(residuals) * rejection_tolerance
            case RejectionDirection.LO:
                outliers = residuals < -np.std(residuals) * rejection_tolerance
            case _:
                assert_never(rejection_direction)

        if not np.any(outliers):
            break

        mask[np.where(mask)[0][outliers]] = False

    return beta
