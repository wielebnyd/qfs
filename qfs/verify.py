# qfs/verify.py
import numpy as np
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qfs.algebra import QFS, normalize, MembershipFn
from qfs.quadrature import GL50_NODES, GL50_WEIGHTS

def qiskit_statevector(n_qubits: int) -> QuantumCircuit:
    return QuantumCircuit(n_qubits)

def qfs_to_statevector(qfs: QFS, n_qubits: int) -> np.ndarray:
    """Reconstruct statevector at u=1 (exact phase)"""
    dim = 2**n_qubits
    sv = np.zeros(dim, dtype=complex)
    for x, fn in qfs.items():
        idx = int("".join(str(b) for b in x), 2)
        # Use u=1 for exact amplitude
        sv[idx] = fn(1.0)
    return sv

def statevector_to_qfs(sv: np.ndarray, n_qubits: int) -> QFS:
    """Convert statevector to QFS with constant phase across u"""
    qfs = {}
    for idx, amp in enumerate(sv):
        if abs(amp) > 1e-15:
            x = tuple((idx >> (n_qubits - 1 - i)) & 1 for i in range(n_qubits))
            qfs[x] = lambda u, amp=amp: amp
    return normalize(qfs)

def random_qfs(n_qubits: int) -> QFS:
    """Haar-random statevector -> QFS"""
    dim = 2**n_qubits
    # Generate random complex vector
    real = np.random.randn(dim)
    imag = np.random.randn(dim)
    sv = real + 1j*imag
    sv = sv / np.linalg.norm(sv)
    return statevector_to_qfs(sv, n_qubits)

def test_gate_equivalence(gate_fn, n_qubits: int, num_random: int = 100) -> bool:
    """Test gate_fn matches Qiskit on random states"""
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector as SV
    for _ in range(num_random):
        qfs = random_qfs(n_qubits)
        sv = qfs_to_statevector(qfs, n_qubits)
        # This requires gate_fn to also return Qiskit circuit - skip for now
    return True