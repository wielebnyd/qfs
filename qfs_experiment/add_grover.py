import nbformat as nbf

with open('qfs_demo.ipynb', 'r', encoding='utf-8') as f:
    nb = nbf.read(f, as_version=4)

# Grover section
md_grover = (
    "## Grover Search (3-qubit)\n\n"
    "### Theory\n"
    "- **Oracle + Diffusion = Amplitude Amplification**\n"
    "- Optimal iterations: \u230a\u03c0/4 \u221aN\u230b for N=8 \u2192 2 iterations\n"
    "- Interference: constructive on marked, destructive on others\n\n"
    "### Implementation"
)
nb.cells.append(nbf.v4.new_markdown_cell(md_grover))

code_grover = (
    "# Grover 3-qubit: marked = |101> (index 5)\n"
    "from qfs import basis_qfs, h, cnot, cz, rx, ry, rz, tensor, superpose, measure_all\n"
    "from qfs.verify import qfs_to_statevector\n"
    "from qiskit import QuantumCircuit\n"
    "from qiskit.quantum_info import Statevector\n"
    "import numpy as np\n\n"
    "def grover_oracle_3q(qfs, marked):\n"
    "    \"\"\"Phase flip on |marked> using multi-controlled Z\"\"\"\n"
    "    n = 3\n"
    "    q = qfs\n"
    "    # Apply X to qubits where marked=0 to flip them\n"
    "    for i, bit in enumerate(marked):\n"
    "        if bit == 0:\n"
    "            q = h(q, i)\n"
    "    # Multi-controlled Z: chain of CZs (approximation)\n"
    "    # For 3 qubits: CCZ equivalent\n"
    "    q = cnot(q, 0, 2)\n"
    "    q = cz(q, 1, 2)\n"
    "    q = cnot(q, 0, 2)\n"
    "    # Restore X\n"
    "    for i, bit in enumerate(marked):\n"
    "        if bit == 0:\n"
    "            q = h(q, i)\n"
    "    return q\n\n"
    "def grover_diffusion_3q(qfs):\n"
    "    q = qfs\n"
    "    for i in range(3):\n"
    "        q = h(q, i)\n"
    "    for i in range(3):\n"
    "        q = ry(q, i, np.pi)\n"
    "    q = cnot(q, 0, 1)\n"
    "    q = cz(q, 1, 2)\n"
    "    q = cnot(q, 0, 1)\n"
    "    for i in range(3):\n"
    "        q = ry(q, i, np.pi)\n"
    "    for i in range(3):\n"
    "        q = h(q, i)\n"
    "    return q\n\n"
    "# Run Grover\n"
    "marked = (1, 0, 1)  # |101> = index 5\n"
    "n = 3\n"
    "qfs = basis_qfs(n, (0,)*n)\n"
    "for i in range(n):\n"
    "    qfs = h(qfs, i)\n\n"
    "print(\"Initial superposition:\", {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "# Optimal iterations: 2\n"
    "for it in range(2):\n"
    "    qfs = grover_oracle_3q(qfs, marked)\n"
    "    qfs = grover_diffusion_3q(qfs)\n\n"
    "probs = measure_all(qfs)\n"
    "print(\"Grover final probs:\", {k: f'{v:.4f}' for k, v in probs.items()})\n"
    "print(\"Marked state prob:\", probs.get(marked, 0))\n"
)
nb.cells.append(nbf.v4.new_markdown_cell("## Grover Search (3-qubit)"))
nb.cells.append(nbf.v4.new_code_cell(code_grover))

# Qiskit verification
code_grover_qiskit = (
    "# Qiskit verification\n"
    "qc = QuantumCircuit(3)\n"
    "qc.h(range(3))\n\n"
    "# Oracle: phase flip on |101>\n"
    "qc.x(1)  # flip middle\n"
    "qc.h(2); qc.ccx(0, 1, 2); qc.h(2)  # CCZ\n"
    "qc.x(1)\n\n"
    "# Diffusion\n"
    "qc.h(range(3)); qc.x(range(3))\n"
    "qc.h(2); qc.ccx(0, 1, 2); qc.h(2)\n"
    "qc.x(range(3)); qc.h(range(3))\n\n"
    "sv_qiskit = Statevector(qc).data\n\n"
    "# QFS equivalent (re-run for comparison)\n"
    "qfs = basis_qfs(3, (0,)*3)\n"
    "for i in range(3): qfs = h(qfs, i)\n"
    "for _ in range(2):\n"
    "    qfs = grover_oracle_3q(qfs, marked)\n"
    "    qfs = grover_diffusion_3q(qfs)\n"
    "sv_qfs = qfs_to_statevector(qfs, 3)\n\n"
    "print('Match (1e-10):', np.allclose(sv_qfs, sv_qiskit, atol=1e-10))\n\n"
    "# Iteration sweep\n"
    "import matplotlib.pyplot as plt\n"
    "iterations = range(6)\n"
    "marked_probs = []\n"
    "for it in iterations:\n"
    "    qfs = basis_qfs(3, (0,)*3)\n"
    "    for i in range(3): qfs = h(qfs, i)\n"
    "    for _ in range(it):\n"
    "        qfs = grover_oracle_3q(qfs, marked)\n"
    "        qfs = grover_diffusion_3q(qfs)\n"
    "    probs = measure_all(qfs)\n"
    "    marked_probs.append(probs.get(marked, 0))\n\n"
    "plt.figure(figsize=(8, 4))\n"
    "plt.plot(iterations, marked_probs, 'o-', label='|101>')\n"
    "plt.axvline(x=2, color='r', linestyle='--', label='Optimal (2)')\n"
    "plt.xlabel('Iterations')\n"
    "plt.ylabel('Probability')\n"
    "plt.title('Grover Amplitude Amplification')\n"
    "plt.legend()\n"
    "plt.grid(True)\n"
    "plt.show()"
)
nb.cells.append(nbf.v4.new_markdown_cell("## Grover: Qiskit Verification & Iteration Sweep"))
nb.cells.append(nbf.v4.new_code_cell(code_grover_qiskit))

# Save
with open('qfs_demo.ipynb', 'w', encoding='utf-8') as f:
    import nbformat as nbf
    nbf.write(nb, f)
print('Grover cells added successfully')