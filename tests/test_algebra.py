# tests/test_algebra.py
import numpy as np
import pytest
from qfs.algebra import QFS, normalize, is_normalized, basis_qfs, zero_qfs, h, rz, rx, s, t, cnot, cz, tensor, superpose, qfs_equal, measure, measure_all
from qfs.verify import qfs_to_statevector, random_qfs
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

def test_basis_qfs_normalized():
    qfs = basis_qfs(2, (1, 0))
    assert is_normalized(qfs)
    # Only |10⟩ has non-zero membership
    assert len(qfs) == 1
    assert (1, 0) in qfs

def test_normalize_preserves_relative_phases():
    qfs = {(0,): lambda u: 1+0j, (1,): lambda u: 1j}
    qfs_n = normalize(qfs)
    # Amplitudes should be 1/√2 each, phases preserved
    for u in [0.0, 0.5, 1.0]:
        vals = np.array([qfs_n[x](u) for x in [(0,), (1,)]])
        assert np.allclose(np.abs(vals), 1/np.sqrt(2))
        assert np.angle(vals[1]) - np.angle(vals[0]) == np.pi/2

def test_zero_qfs_not_normalized():
    qfs = zero_qfs(3)
    assert not is_normalized(qfs)
    assert len(qfs) == 0

@pytest.mark.parametrize("gate_name,gate_fn,qiskit_args", [
    ("H", lambda q, qb: h(q, qb), {}),
    ("Rz", lambda q, qb: rz(q, qb, 0.7), {"theta": 0.7}),
    ("Rx", lambda q, qb: rx(q, qb, 1.3), {"theta": 1.3}),
    ("S", lambda q, qb: s(q, qb), {}),
    ("T", lambda q, qb: t(q, qb), {}),
])
def test_1q_gate_matches_qiskit(gate_name, gate_fn, qiskit_args):
    for n in [1, 2, 3]:
        for _ in range(20):
            # Random initial QFS
            qfs_init = random_qfs(n)
            qubit_qiskit = np.random.randint(n)  # Qiskit: 0 = LSB
            qubit_qfs = n - 1 - qubit_qiskit     # QFS: 0 = MSB (leftmost in tuple)
            # Apply via QFS
            qfs_out = gate_fn(qfs_init, qubit_qfs)
            # Apply via Qiskit
            sv_init = qfs_to_statevector(qfs_init, n)
            qc = QuantumCircuit(n)
            if gate_name == "Rz":
                qc.rz(qiskit_args["theta"], qubit_qiskit)
            elif gate_name == "Rx":
                qc.rx(qiskit_args["theta"], qubit_qiskit)
            else:
                getattr(qc, gate_name.lower())(qubit_qiskit)
            # Use Operator for unitary evolution
            from qiskit.quantum_info import Operator
            sv_out = (Operator(qc).data @ sv_init.reshape(-1, 1)).flatten()
            # Compare
            qfs_sv = qfs_to_statevector(qfs_out, n)
            assert np.allclose(qfs_sv, sv_out, atol=1e-12, rtol=1e-12), f"gate={gate_name}, n={n}"

@pytest.mark.parametrize("gate_name,gate_fn", [
    ("CNOT", lambda q, c, t: cnot(q, c, t)),
    ("CZ",   lambda q, c, t: cz(q, c, t)),
])
def test_2q_gate_matches_qiskit(gate_name, gate_fn):
    for n in [2, 3, 4]:
        for _ in range(20):
            qfs_init = random_qfs(n)
            c, t = np.random.choice(n, 2, replace=False)
            # Convert Qiskit qubit indices (0=LSB) to QFS indices (0=MSB)
            c_qfs = n - 1 - c
            t_qfs = n - 1 - t
            qfs_out = gate_fn(qfs_init, c_qfs, t_qfs)
            sv_init = qfs_to_statevector(qfs_init, n)
            qc = QuantumCircuit(n)
            if gate_name == "CNOT":
                qc.cx(c, t)
            else:
                qc.cz(c, t)
            from qiskit.quantum_info import Operator
            sv_out = (Operator(qc).data @ sv_init.reshape(-1, 1)).flatten()
            qfs_sv = qfs_to_statevector(qfs_out, n)
            assert np.allclose(qfs_sv, sv_out, atol=1e-12, rtol=1e-12), f"gate={gate_name}, n={n}"

def test_tensor_product_independence():
    qfs_a = basis_qfs(1, (0,))
    qfs_b = basis_qfs(1, (1,))
    qfs_ab = tensor([qfs_a, qfs_b])
    assert len(qfs_ab) == 1
    assert (0, 1) in qfs_ab

def test_superposition_interference():
    # |+⟩ = (|0⟩ + |1⟩)/√2 via superpose
    qfs_0 = basis_qfs(1, (0,))
    qfs_1 = basis_qfs(1, (1,))
    qfs_plus = superpose([(1/np.sqrt(2), qfs_0), (1/np.sqrt(2), qfs_1)])
    qfs_h = h(basis_qfs(1, (0,)), 0)
    assert qfs_equal(qfs_plus, qfs_h)

def test_superposition_phase_interference():
    # |−⟩ = (|0⟩ - |1⟩)/√2
    qfs_0 = basis_qfs(1, (0,))
    qfs_1 = basis_qfs(1, (1,))
    qfs_minus = superpose([(1/np.sqrt(2), qfs_0), (-1/np.sqrt(2), qfs_1)])
    # H|1⟩ = |−⟩
    qfs_h1 = h(basis_qfs(1, (1,)), 0)
    assert qfs_equal(qfs_minus, qfs_h1)

def test_measure_basis_state():
    qfs = basis_qfs(3, (1, 0, 1))
    probs = measure_all(qfs)
    assert probs == {(1, 0, 1): 1.0}

def test_measure_superposition():
    qfs = h(basis_qfs(1, (0,)), 0)  # |+⟩
    probs = measure_all(qfs)
    assert np.allclose(probs[(0,)], 0.5)
    assert np.allclose(probs[(1,)], 0.5)

def test_measure_partial():
    # Bell state: measure first qubit only
    qfs = bell_state()  # defined in test
    probs = measure(qfs, qubits=[0])
    assert np.allclose(probs[(0,)], 0.5)
    assert np.allclose(probs[(1,)], 0.5)

def test_measure_near_zero():
    # Amplitude ~1e-10 should not underflow
    qfs = normalize({(0,): lambda u: 1e-10, (1,): lambda u: 1.0})
    probs = measure_all(qfs)
    assert probs[(0,)] < 1e-19
    assert abs(probs[(1,)] - 1.0) < 1e-12

def bell_state() -> QFS:
    """Helper to create Bell state |Φ⁺⟩ = (|00⟩ + |11⟩)/√2"""
    qfs = basis_qfs(2, (0, 0))
    qfs = h(qfs, 0)
    qfs = cnot(qfs, 0, 1)
    return qfs

def test_deep_circuit_drift():
    """Random circuit depth 10 should match Qiskit to 1e-10"""
    from qfs.verify import qfs_to_statevector
    from qfs.algebra import basis_qfs
    from qiskit import QuantumCircuit
    from qiskit.quantum_info import Statevector
    import numpy as np

    for n in [2]:
        for _ in range(2):  # Minimal iterations for speed
            # Start both from |00...0⟩
            qfs = basis_qfs(n, tuple([0]*n))
            qc = QuantumCircuit(n)
            # Apply 10 random gates
            for _ in range(10):
                gate = np.random.choice(['h', 'rx', 'rz', 'cx', 'cz'])
                if gate == 'h':
                    q = np.random.randint(n)
                    qc.h(q)
                    qfs = h(qfs, n - 1 - q)
                elif gate in ['rx', 'rz']:
                    q = np.random.randint(n)
                    theta = np.random.uniform(0, 2*np.pi)
                    if gate == 'rx':
                        qc.rx(theta, q)
                        qfs = rx(qfs, n - 1 - q, theta)
                    else:
                        qc.rz(theta, q)
                        qfs = rz(qfs, n - 1 - q, theta)
                else:
                    c, t = np.random.choice(n, 2, replace=False)
                    if gate == 'cx':
                        qc.cx(c, t)
                        qfs = cnot(qfs, n - 1 - c, n - 1 - t)
                    else:
                        qc.cz(c, t)
                        qfs = cz(qfs, n - 1 - c, n - 1 - t)
            sv_qiskit = Statevector(qc).data
            sv_qfs = qfs_to_statevector(qfs, n)
            assert np.allclose(sv_qfs, sv_qiskit, atol=1e-10, rtol=1e-10), f"n={n}"