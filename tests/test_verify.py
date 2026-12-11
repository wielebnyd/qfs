# tests/test_verify.py
import numpy as np
from qfs.verify import qfs_to_statevector, statevector_to_qfs, random_qfs
from qfs.algebra import measure_all, is_normalized

def test_qfs_statevector_roundtrip():
    for n in [1, 2, 3, 4]:
        for _ in range(10):
            qfs = random_qfs(n)
            sv = qfs_to_statevector(qfs, n)
            qfs2 = statevector_to_qfs(sv, n)
            sv2 = qfs_to_statevector(qfs2, n)
            assert np.allclose(sv, sv2, atol=1e-12)

def test_random_qfs_normalized():
    for n in [1, 2, 3, 5]:
        for _ in range(20):
            qfs = random_qfs(n)
            assert is_normalized(qfs)
            probs = measure_all(qfs)
            assert abs(sum(probs.values()) - 1.0) < 1e-12