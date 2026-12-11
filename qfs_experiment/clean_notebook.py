import nbformat as nbf

with open('qfs_demo.ipynb', 'r', encoding='utf-8') as f:
    nb = nbf.read(f, as_version=4)

# Keep only cells up to the Bell state verification, then add clean Grover
new_cells = []
keep = True
for i, cell in enumerate(nb.cells):
    if i >= 10:  # Skip everything after the initial verification (cell index 10+)
        keep = False
    if keep:
        new_cells.append(cell)

# Now add clean Grover section
md_grover = (
    "## Grover Search (2-qubit)\n\n"
    "### Theory\n"
    "- **Oracle + Diffusion = Amplitude Amplification**\n"
    "- Optimal iterations: \u230a\u03c0/4 \u221aN\u230b for N=4 \u2192 1 iteration\n"
    "- Interference: constructive on marked, destructive on others\n\n"
    "QFS provides a built-in `grover_2q()` with marked state |11>.\n\n"
    "### Implementation"
)
new_cells.append(nbf.v4.new_markdown_cell(md_grover))

code_grover = (
    "# Grover 2-qubit: marked = |11> (built-in)\n"
    "from qfs import grover_2q, measure_all\n\n"
    "qfs = grover_2q()\n"
    "probs = measure_all(qfs)\n"
    "print(\"Grover 2q probs:\", {k: f'{v:.4f}' for k, v in probs.items()})\n"
    "print(\"Marked |11> prob:\", probs.get((1, 1), 0))"
)
new_cells.append(nbf.v4.new_code_cell(code_grover))

# Qiskit verification
code_grover_qiskit = (
    "# Qiskit verification\n"
    "from qiskit import QuantumCircuit\n"
    "from qiskit.quantum_info import Statevector\n"
    "from qfs.verify import qfs_to_statevector\n"
    "from qfs import grover_2q\n"
    "import numpy as np\n\n"
    "# Qiskit Grover for |11>\n"
    "qc = QuantumCircuit(2)\n"
    "qc.h(range(2))  # H on both\n"
    "# Oracle: CZ (phase flip on |11>)\n"
    "qc.cz(0, 1)\n"
    "# Diffusion\n"
    "qc.h(range(2)); qc.x(range(2))\n"
    "qc.cz(0, 1)\n"
    "qc.x(range(2)); qc.h(range(2))\n\n"
    "sv_qiskit = Statevector(qc).data\n\n"
    "# QFS equivalent\n"
    "qfs = grover_2q()\n"
    "sv_qfs = qfs_to_statevector(qfs, 2)\n\n"
    "print('Match (1e-12):', np.allclose(sv_qfs, sv_qiskit, atol=1e-12))\n\n"
    "# Show statevector comparison\n"
    "print('Qiskit:', np.round(sv_qiskit, 6))\n"
    "print('QFS:   ', np.round(sv_qfs, 6))"
)
new_cells.append(nbf.v4.new_markdown_cell("## Grover: Qiskit Verification"))
new_cells.append(nbf.v4.new_code_cell(code_grover_qiskit))

# Save
nb.cells = new_cells
with open('qfs_demo.ipynb', 'w', encoding='utf-8') as f:
    nbf.write(nb, f)
print('Notebook cleaned and Grover added successfully')