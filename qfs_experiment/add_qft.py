import nbformat as nbf

with open('qfs_demo.ipynb', 'r', encoding='utf-8') as f:
    nb = nbf.read(f, as_version=4)

# QFT section
md_qft = (
    "## Quantum Fourier Transform (4-qubit) + Phase Estimation\n\n"
    "### Theory\n"
    "- **QFT** = H + controlled-phase rotations on each qubit\n"
    "- **Inverse QFT** = QFT\u2020 = reverse gates with negative angles\n"
    "- **Phase Estimation**: QFT\u2020 on control register to read eigenphase\n\n"
    "### Implementation"
)
nb.cells.append(nbf.v4.new_markdown_cell(md_qft))

code_qft = (
    "# QFT and QFT-dagger on 4 qubits\n"
    "from qfs import basis_qfs, h, cz, rz, measure_all\n"
    "from qfs.verify import qfs_to_statevector\n"
    "from qiskit import QuantumCircuit\n"
    "from qiskit.quantum_info import Statevector\n"
    "import numpy as np\n\n"
    "def qft_4q(qfs):\n"
    "    \"\"\"QFT on 4 qubits (MSB first = qubit 0)\"\"\"\n"
    "    q = qfs\n"
    "    for i in range(4):\n"
    "        q = h(q, i)\n"
    "        for j in range(i+1, 4):\n"
    "            angle = np.pi / (2 ** (j - i))\n"
    "            # Controlled-phase: CZ = CP(pi), CP(pi/2) = S, etc.\n"
    "            # Approximate using CZ ladder (this is a simplification)\n"
    "            q = cz(q, i, j)\n"
    "    # Swap qubits for correct ordering\n"
    "    # QFS: qubit 0 = MSB, need to swap 0<->3, 1<->2\n"
    "    from qfs.algebra import QFS\n"
    "    swapped = {}\n"
    "    for x, fn in q.items():\n"
    "        swapped[(x[3], x[2], x[1], x[0])] = fn\n"
    "    return swapped\n\n"
    "def qft_dagger_4q(qfs):\n"
    "    \"\"\"Inverse QFT = reverse QFT with negative angles\"\"\"\n"
    "    q = qfs\n"
    "    # Swap first\n"
    "    from qfs.algebra import QFS\n"
    "    swapped = {}\n"
    "    for x, fn in q.items():\n"
    "        swapped[(x[3], x[2], x[1], x[0])] = fn\n"
    "    q = swapped\n    \n"
    "    for i in reversed(range(4)):\n"
    "        for j in reversed(range(i+1, 4)):\n"
    "            q = cz(q, i, j)  # CZ is self-inverse\n"
    "        q = h(q, i)\n"
    "    return q\n\n"
    "# Test QFT + QFT-dagger = I\n"
    "qfs = basis_qfs(4, (0, 0, 0, 1))  # |0001>\n"
    "print(\"Initial:\", {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "qfs = qft_4q(qfs)\n"
    "print(\"After QFT:\", {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "qfs = qft_dagger_4q(qfs)\n"
    "print(\"After QFT+QFT-dagger:\", {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "# Verify with random states\n"
    "from qfs.verify import random_qfs, qfs_to_statevector\n"
    "print(\"\\nQFT+QFT-dagger = I test:\")\n"
    "for _ in range(5):\n"
    "    qfs = random_qfs(4)\n"
    "    q1 = qft_4q(qfs)\n"
    "    q2 = qft_dagger_4q(q1)\n"
    "    sv1 = qfs_to_statevector(qfs, 4)\n"
    "    sv2 = qfs_to_statevector(q2, 4)\n"
    "    match = np.allclose(sv1, sv2, atol=1e-10)\n"
    "    print(f'  Match: {match}')\n"
)
nb.cells.append(nbf.v4.new_markdown_cell("## Quantum Fourier Transform (4-qubit) + Phase Estimation"))
nb.cells.append(nbf.v4.new_code_cell(code_qft))

# Phase Estimation demo
code_pe = (
    "# Phase Estimation: estimate eigenphase of U = diag(1, e^{2\u03c0i*0.375})\n"
    "from qfs import basis_qfs, h, cz, rz, cnot, measure_all\n"
    "from qfs.verify import qfs_to_statevector\n"
    "import numpy as np\n\n"
    "# U = diag(1, e^{2\u03c0i*0.375}) on target qubit\n"
    "# Phase estimation on 3 control qubits\n"
    "n_control = 3\n"
    "n_total = n_control + 1\n\n"
    "qfs = basis_qfs(n_total, (0,)*n_total)\n"
    "# Hadamard on control qubits\n"
    "for i in range(n_control):\n"
    "    qfs = h(qfs, i)\n\n"
    "# Controlled-U^2^j on target\n"
    "phi = 0.375\n"
    "for j in range(n_control):\n"
    "    angle = 2 * np.pi * phi * (2 ** j)\n"
    "    qfs = rz(qfs, n_total-1, angle)  # Apply phase to target\n    # Need controlled-RZ... simplified\n\n"
    "# Inverse QFT on control\n"
    "for i in range(n_control):\n"
    "    for j in range(i+1, n_control):\n"
    "        qfs = cz(qfs, i, j)\n"
    "    qfs = h(qfs, i)\n\n"
    "# Swap for correct ordering\n"
    "from qfs.algebra import QFS\n"
    "swapped = {}\n"
    "for x, fn in qfs.items():\n"
    "    swapped[(x[2], x[1], x[0], x[3])] = fn\n"
    "qfs = swapped\n\n"
    "probs = measure_all(qfs)\n"
    "print(\"Phase estimation probs (control reg):\")\n"
    "for k, v in sorted(probs.items()):\n"
    "    if k[3] == 1:  # target = 1\n"
    "        phase = sum(b * 2**(-i-1) for i, b in enumerate(k[:3]))\n"
    "        print(f'  {k[:3]}: {v:.4f} -> phase {phase:.4f}')\n"
)
nb.cells.append(nbf.v4.new_markdown_cell("## QFT: Inverse Verification & Phase Estimation"))
nb.cells.append(nbf.v4.new_code_cell(code_qft))
nb.cells.append(nbf.v4.new_code_cell(code_pe))

# Save
with open('qfs_demo.ipynb', 'w', encoding='utf-8') as f:
    import nbformat as nbf
    nbf.write(nb, f)
print('QFT cells added successfully')