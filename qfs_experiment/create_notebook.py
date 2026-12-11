import nbformat as nbf

nb = nbf.v4.new_notebook()
nb.metadata = {
    'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
    'language_info': {'name': 'python', 'version': '3.10'}
}

# Cell 1: Title and intro
md1 = (
    "# Quantum Fuzzy Sets (QFS) - Algorithm Demo Notebook\n\n"
    "This notebook demonstrates quantum algorithms implemented **purely in QFS** -- "
    "a classical algebraic formalism where every quantum gate has a corresponding "
    "fuzzy operator acting on Type-2 complex-valued membership functions mu(x, u). "
    "No QPU required.\n\n"
    "## What is QFS?\n\n"
    "- **Membership function**: mu(x, u) = r(x,u) * e^{i*phi(x,u)} -- complex-valued, "
    "Type-2 (u in [0,1] = phase resolution)\n"
    "- **Quantum state**: QFS = dict[tuple[int], Callable[[float], complex]] -- "
    "sparse in basis x, functional in u\n"
    "- **Gates**: Pure functions QFS -> QFS (H, Rx, Ry, Rz, S, T, CNOT, CZ, ...)\n"
    "- **Superposition**: Pointwise linear combination in C -- **interference is "
    "automatic** via complex addition\n"
    "- **Measurement**: Born rule as defuzzification: P(x) = int |mu(x,u)|^2 du\n\n"
    "Key difference from classical fuzzy logic: **interference emerges from complex "
    "arithmetic**, not from probabilistic mixing."
)
nb.cells.append(nbf.v4.new_markdown_cell(md1))

# Cell 2: Imports
code1 = (
    "# Setup & imports\n"
    "import numpy as np\n"
    "import matplotlib.pyplot as plt\n"
    "from qfs import (\n"
    "    basis_qfs, h, cnot, cz, rx, ry, rz, s, t,\n"
    "    tensor, superpose, measure_all, measure,\n"
    "    bell_state, ghz_state, grover_2q, qft_3q, chsh_value\n"
    ")\n"
    "from qfs.verify import qfs_to_statevector, statevector_to_qfs, random_qfs\n"
    "from qiskit import QuantumCircuit\n"
    "from qiskit.quantum_info import Statevector\n\n"
    "np.random.seed(42)\n"
    "print('Imports OK')"
)
nb.cells.append(nbf.v4.new_code_cell(code1))

# Cell 3: QFS Basics
nb.cells.append(nbf.v4.new_markdown_cell("## QFS Basics Demo"))

code2 = (
    "# Create |00>\n"
    "qfs = basis_qfs(2, (0, 0))\n"
    "print('|00>:', {k: v(1.0) for k, v in qfs.items()})\n\n"
    "# Hadamard on qubit 0 (MSB)\n"
    "qfs = h(qfs, 0)\n"
    "print('After H_0:', {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "# CNOT(0, 1)\n"
    "qfs = cnot(qfs, 0, 1)\n"
    "print('After CNOT(0,1):', {k: f'{v(1.0):.3f}' for k, v in qfs.items()})\n\n"
    "# Measure\n"
    "probs = measure_all(qfs)\n"
    "print('Probabilities:', {k: f'{v:.4f}' for k, v in probs.items()})"
)
nb.cells.append(nbf.v4.new_code_cell(code2))

# Cell 4: Bell state
nb.cells.append(nbf.v4.new_markdown_cell("## Built-in Bell State"))
code3 = (
    "# Using built-in example\n"
    "qfs = bell_state()\n"
    "probs = measure_all(qfs)\n"
    "print('Bell state |Phi+>:', {k: f'{v:.4f}' for k, v in probs.items()})"
)
nb.cells.append(nbf.v4.new_code_cell(code3))

# Cell 5: Verification
nb.cells.append(nbf.v4.new_markdown_cell("## Verification vs Qiskit"))
code4 = (
    "# Same circuit in Qiskit\n"
    "qc = QuantumCircuit(2)\n"
    "qc.h(0); qc.cx(0, 1)\n"
    "sv_qiskit = Statevector(qc).data\n\n"
    "# QFS equivalent\n"
    "qfs = bell_state()\n"
    "sv_qfs = qfs_to_statevector(qfs, 2)\n\n"
    "print('Qiskit statevector:', np.round(sv_qiskit, 6))\n"
    "print('QFS statevector:',  np.round(sv_qfs, 6))\n"
    "print('Match (1e-12):', np.allclose(sv_qfs, sv_qiskit, atol=1e-12))"
)
nb.cells.append(nbf.v4.new_code_cell(code4))

# Save
nb.metadata = {
    'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
    'language_info': {'name': 'python', 'version': '3.10'}
}
with open('qfs_demo.ipynb', 'w', encoding='utf-8') as f:
    import nbformat as nbf
    nbf.write(nb, f)
print('Notebook written successfully')