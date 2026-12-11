# tests/test_quadrature.py
import numpy as np
from qfs.quadrature import GL50_NODES, GL50_WEIGHTS, integrate_u

def test_gl50_exact_polynomials():
    # Gauss-Legendre 50pt integrates polynomials up to degree 99 exactly (in exact arithmetic)
    # In floating point, precision degrades for high degrees; use 1e-12 tolerance
    for deg in range(100):
        coeffs = np.random.randn(deg + 1)
        poly = np.polynomial.Polynomial(coeffs)
        exact = poly.integ()(1.0) - poly.integ()(0.0)
        approx = integrate_u(lambda u: poly(u))
        assert np.abs(exact - approx) < 1e-12, f"deg={deg}, err={np.abs(exact - approx)}"

def test_gl50_nodes_weights_shape():
    assert GL50_NODES.shape == (50,)
    assert GL50_WEIGHTS.shape == (50,)
    # Nodes should be in [0,1]
    assert np.all(GL50_NODES >= 0) and np.all(GL50_NODES <= 1)
    # Weights should be positive and sum to 1
    assert np.all(GL50_WEIGHTS > 0)
    assert np.abs(np.sum(GL50_WEIGHTS) - 1.0) < 1e-14

def test_integrate_constant():
    assert np.abs(integrate_u(lambda u: 1.0) - 1.0) < 1e-14

def test_integrate_linear():
    # ∫₀¹ u du = 0.5
    assert np.abs(integrate_u(lambda u: u) - 0.5) < 1e-14

def test_integrate_complex():
    # ∫₀¹ e^{iu} du = (e^i - 1)/i
    exact = (np.exp(1j) - 1) / 1j
    approx = integrate_u(lambda u: np.exp(1j * u))
    assert np.abs(exact - approx) < 1e-12