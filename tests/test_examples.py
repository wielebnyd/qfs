# tests/test_examples.py
import numpy as np
from qfs.examples import bell_state, ghz_state, grover_2q, qft_3q, chsh_value
from qfs.algebra import measure_all
from qfs.verify import qfs_to_statevector

def test_bell_state_correlations():
    qfs = bell_state()
    probs = measure_all(qfs)
    assert np.allclose(probs[(0,0)], 0.5)
    assert np.allclose(probs[(1,1)], 0.5)
    assert (0,1) not in probs
    assert (1,0) not in probs

def test_chsh_violation():
    # CHSH > 2 proves quantum correlation
    qfs = bell_state()
    S = chsh_value(qfs)
    assert S > 2.0  # Quantum max = 2√2 ≈ 2.828
    assert S < 2.83

def test_grover_2q_marked_11():
    qfs = grover_2q(marked=(1,1))
    probs = measure_all(qfs)
    assert probs[(1,1)] > 0.9  # Single iteration amplifies to ~1

def test_ghz_4q_entanglement():
    qfs = ghz_state(4)
    probs = measure_all(qfs)
    assert np.allclose(probs[(0,0,0,0)], 0.5)
    assert np.allclose(probs[(1,1,1,1)], 0.5)

def test_qft_3q_matches_qiskit():
    qfs = qft_3q()
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    qc = QuantumCircuit(3)
    qc.h(0); qc.cp(np.pi/2, 0, 1); qc.cp(np.pi/4, 0, 2)
    qc.h(1); qc.cp(np.pi/2, 1, 2); qc.h(2)
    qc.swap(0, 2)
    sv_qiskit = Statevector(qc).data
    sv_qfs = qfs_to_statevector(qfs, 3)
    assert np.allclose(sv_qfs, sv_qiskit, atol=1e-12)