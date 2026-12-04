"""
Filename: wfsel.math.builders.py
Author: William Chuter-Davies
"""

# Related Third-party Imports
import numpy as np
from functools import partial

# Local Application/Library Specific Imports
from wfsel.math.types import Basis


def build_X(
    x: np.ndarray,
    basis: Basis,
) -> np.ndarray:
    """
    Build a design matrix X.

    Parameters
    ----------
    x : np.ndarray
        The 1-dimensional array of independent values
    basis : Basis
        The basis

    Returns
    -------
    np.ndarray
        A design matrix X

    Raises
    ------
    ValueError
        If the dimensionality of x is not 1
    """
    if x.ndim != 1:
        message = f"expected x.ndim == 1: got x.ndim={x.ndim}"

        raise ValueError(message)

    return np.array(
        [
            [
                basis_function(x_i)
                for basis_function
                in basis
            ]
            for x_i
            in x
        ]
    )


def build_y(
    y: np.ndarray,
) -> np.ndarray:
    """
    Build a column vector y.

    Parameters
    ----------
    y : np.ndarray
        The 1-dimensional array of dependent values

    Returns
    -------
    np.ndarray
        A column vector y

    Raises
    ------
    ValueError
        If the dimensionality of y is not 1
    """
    if y.ndim != 1:
        message = f"expected y.ndim == 1: got y.ndim={y.ndim}"

        raise ValueError(message)

    return np.asarray(y)


def build_fourier_basis(
    N: int,
    P: float,
) -> Basis:
    """
    Build a fourier basis of the form: f(x) = [1, cos(2pi(1/P)x),
    sin(2pi(1/P)x), ..., cos(2pi(N/P)x), sin(2pi(N/P)x)].

    Parameters
    ----------
    N : int
        The number of harmonic terms
    P : float
        The period

    Returns
    -------
    Basis
        A basis
    """

    def _basis_function_constant(
        _: float,
        /,
    ) -> float:
        return 1.0

    def _basis_function_cos(
        x: float,
        /,
        n: int,
        P: float,
    ) -> float:
        return np.cos(2 * np.pi * (n / P) * x)

    def _basis_function_sin(
        x: float,
        /,
        n: int,
        P: float,
    ) -> float:
        return np.sin(2 * np.pi * (n / P) * x)

    basis = [_basis_function_constant]

    for n in range(1, N + 1):
        basis.append(partial(_basis_function_cos, n=n, P=P))  # type: ignore[arg-type]
        basis.append(partial(_basis_function_sin, n=n, P=P))  # type: ignore[arg-type]

    return basis
