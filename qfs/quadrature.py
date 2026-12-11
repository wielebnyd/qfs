# qfs/quadrature.py
import numpy as np
from numpy.polynomial.legendre import leggauss

# Gauss-Legendre on [-1,1] -> map to [0,1]
_nodes, _weights = leggauss(50)
GL50_NODES = (_nodes + 1) / 2
GL50_WEIGHTS = _weights / 2

def integrate_u(f):
    """∫₀¹ f(u) du ≈ Σ wᵢ f(uᵢ)"""
    return np.sum(GL50_WEIGHTS * np.array([f(u) for u in GL50_NODES]))