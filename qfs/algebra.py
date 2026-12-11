# qfs/algebra.py
from __future__ import annotations
from typing import Callable, Dict, Tuple
import numpy as np
from qfs.quadrature import integrate_u, GL50_NODES

MembershipFn = Callable[[float], complex]
QFS = Dict[Tuple[int, ...], MembershipFn]

def zero_qfs(n_qubits: int) -> QFS:
    return {}

def basis_qfs(n_qubits: int, x: Tuple[int, ...]) -> QFS:
    assert len(x) == n_qubits
    assert all(b in (0, 1) for b in x)
    return {x: lambda u: 1.0 + 0j}

def _norm_sq(qfs: QFS) -> float:
    return float(integrate_u(lambda u: sum(abs(fn(u))**2 for fn in qfs.values())))

def is_normalized(qfs: QFS, tol: float = 1e-12) -> bool:
    return abs(_norm_sq(qfs) - 1.0) < tol

def normalize(qfs: QFS) -> QFS:
    norm = np.sqrt(_norm_sq(qfs))
    if norm == 0:
        raise ValueError("Cannot normalize zero QFS")
    return {x: (lambda fn: lambda u: fn(u) / norm)(fn) for x, fn in qfs.items()}

def _is_zero_fn(fn: MembershipFn) -> bool:
    # Heuristic: zero at all quadrature nodes
    return all(abs(fn(u)) < 1e-15 for u in GL50_NODES)

def _apply_1q(qfs: QFS, qubit: int, op: Callable[[complex, complex], Tuple[complex, complex]]) -> QFS:
    """op(a, b) -> (a', b') where a=μ(...,0,...), b=μ(...,1,...)"""
    out = {}
    seen = set()
    for x, fn in qfs.items():
        x_list = list(x)
        # Generate paired basis states
        for bit in (0, 1):
            x_list[qubit] = bit
            xb = tuple(x_list)
            if xb in seen:
                continue
            seen.add(xb)
            x0 = xb[:qubit] + (0,) + xb[qubit+1:]
            x1 = xb[:qubit] + (1,) + xb[qubit+1:]
            fn0 = qfs.get(x0, lambda u: 0j)
            fn1 = qfs.get(x1, lambda u: 0j)
            def new_fn(u, fn0=fn0, fn1=fn1, xb=xb):
                a, b = op(fn0(u), fn1(u))
                return a if xb[qubit] == 0 else b
            out[xb] = new_fn
    return {x: fn for x, fn in out.items() if not _is_zero_fn(fn)}

# Hadamard
def h(qfs: QFS, qubit: int) -> QFS:
    return _apply_1q(qfs, qubit, lambda a, b: ((a + b)/np.sqrt(2), (a - b)/np.sqrt(2)))

# Rz (matches Qiskit: diag(e^{-iθ/2}, e^{iθ/2}))
def rz(qfs: QFS, qubit: int, theta: float) -> QFS:
    phase_0 = np.exp(-1j * theta / 2)
    phase_1 = np.exp(1j * theta / 2)
    return _apply_1q(qfs, qubit, lambda a, b: (phase_0 * a, phase_1 * b))

# Rx
def rx(qfs: QFS, qubit: int, theta: float) -> QFS:
    c = np.cos(theta / 2)
    s = -1j * np.sin(theta / 2)
    return _apply_1q(qfs, qubit, lambda a, b: (c * a + s * b, s * a + c * b))

# Ry
def ry(qfs: QFS, qubit: int, theta: float) -> QFS:
    c = np.cos(theta / 2)
    s = np.sin(theta / 2)
    return _apply_1q(qfs, qubit, lambda a, b: (c * a - s * b, s * a + c * b))

# S, T (match Qiskit exactly: diag(1, i) and diag(1, e^{iπ/4}))
def s(qfs: QFS, qubit: int) -> QFS:
    return _apply_1q(qfs, qubit, lambda a, b: (a, 1j * b))

def t(qfs: QFS, qubit: int) -> QFS:
    phase = np.exp(1j * np.pi / 4)
    return _apply_1q(qfs, qubit, lambda a, b: (a, phase * b))

def cnot(qfs: QFS, ctrl: int, tgt: int) -> QFS:
    """CNOT: |c,t⟩ -> |c, t⊕c⟩"""
    out = {}
    for x, fn in qfs.items():
        x_list = list(x)
        if x_list[ctrl] == 1:
            x_list[tgt] ^= 1
        out[tuple(x_list)] = fn
    return out

def cz(qfs: QFS, q1: int, q2: int) -> QFS:
    """CZ: phase flip when both are 1"""
    out = {}
    for x, fn in qfs.items():
        if x[q1] == 1 and x[q2] == 1:
            out[x] = lambda u, fn=fn: -fn(u)
        else:
            out[x] = fn
    return out

def tensor(qfs_list: list[QFS]) -> QFS:
    """Tensor product of independent QFS"""
    if not qfs_list:
        return zero_qfs(0)
    out = {(): lambda u: 1.0 + 0j}
    for qfs in qfs_list:
        new_out = {}
        for x1, fn1 in out.items():
            for x2, fn2 in qfs.items():
                new_out[x1 + x2] = lambda u, fn1=fn1, fn2=fn2: fn1(u) * fn2(u)
        out = new_out
    return {x: fn for x, fn in out.items() if not _is_zero_fn(fn)}

def superpose(terms: list[tuple[complex, QFS]]) -> QFS:
    """Linear combination: Σ αᵢ ψᵢ"""
    out = {}
    for alpha, qfs in terms:
        for x, fn in qfs.items():
            if x in out:
                old_fn = out[x]
                out[x] = lambda u, old_fn=old_fn, fn=fn, alpha=alpha: old_fn(u) + alpha * fn(u)
            else:
                out[x] = lambda u, fn=fn, alpha=alpha: alpha * fn(u)
    return {x: fn for x, fn in out.items() if not _is_zero_fn(fn)}

def qfs_equal(qfs1: QFS, qfs2: QFS, tol: float = 1e-12) -> bool:
    """Check equality at all quadrature nodes"""
    from qfs.quadrature import GL50_NODES
    all_x = set(qfs1.keys()) | set(qfs2.keys())
    for x in all_x:
        fn1 = qfs1.get(x, lambda u: 0j)
        fn2 = qfs2.get(x, lambda u: 0j)
        for u in GL50_NODES:
            if abs(fn1(u) - fn2(u)) > tol:
                return False
    return True

def measure(qfs: QFS, qubits: list[int] | None = None) -> dict[tuple[int, ...], float]:
    """Born rule: P(x) = ∫ |μ(x, u)|² du"""
    from qfs.quadrature import integrate_u
    n = len(next(iter(qfs))) if qfs else 0
    if qubits is None:
        qubits = list(range(n))
    # Group by measured qubits
    outcomes = {}
    for x, fn in qfs.items():
        key = tuple(x[i] for i in qubits)
        if key not in outcomes:
            outcomes[key] = []
        outcomes[key].append(fn)
    # Integrate each outcome
    probs = {}
    for key, fns in outcomes.items():
        def integrand(u):
            return sum(abs(fn(u))**2 for fn in fns)
        probs[key] = float(integrate_u(integrand))
    # Normalize (numerical safety)
    total = sum(probs.values())
    if total > 0:
        probs = {k: v/total for k, v in probs.items()}
    return probs

measure_all = lambda qfs: measure(qfs, None)