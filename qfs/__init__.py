# qfs/__init__.py
from qfs.algebra import (
    QFS, MembershipFn,
    h, rx, ry, rz, s, t,
    cnot, cz,
    tensor, superpose,
    measure, measure_all,
    basis_qfs, zero_qfs, normalize, is_normalized,
)
from qfs.examples import bell_state, ghz_state, grover_2q, qft_3q, chsh_value
from qfs.verify import qfs_to_statevector, statevector_to_qfs, random_qfs

__all__ = [
    'QFS', 'MembershipFn',
    'h', 'rx', 'ry', 'rz', 's', 't',
    'cnot', 'cz',
    'tensor', 'superpose',
    'measure', 'measure_all',
    'basis_qfs', 'zero_qfs', 'normalize', 'is_normalized',
    'bell_state', 'ghz_state', 'grover_2q', 'qft_3q', 'chsh_value',
    'qfs_to_statevector', 'statevector_to_qfs', 'random_qfs',
]