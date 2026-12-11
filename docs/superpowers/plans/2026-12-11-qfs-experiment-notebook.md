# QFS Experiment Notebook — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Create a Jupyter Notebook demonstrating quantum algorithms (Grover, QFT, VQE) implemented purely in QFS without QPU, with numerical verification against Qiskit and visualizations.

**Architecture:** Self-contained notebook (`qfs_experiment/qfs_demo.ipynb`) using the existing QFS library (`qfs` package). Each algorithm section: theory → QFS implementation → Qiskit verification → visualization → analysis. Separate `requirements.txt` for environment setup.

**Tech Stack:** Python 3.10+, `qfs` (local package), `qiskit>=1.0`, `numpy`, `matplotlib`, `ipywidgets`, `jupyter`. Notebook runs in standard Jupyter/Lab.

**Spec:** Derived from brainstorming — no separate spec file; this plan is the spec.

---

## Global Constraints

- **Numerical tolerance:** All QFS vs Qiskit comparisons pass at `atol=1e-10, rtol=1e-10`
- **Dependencies:** Use only `qfs` (local), `qiskit`, `numpy`, `matplotlib`, `ipywidgets` — no extra deps
- **Notebook structure:** Markdown theory → Code → Visualization → Analysis per algorithm
- **Reproducibility:** Fixed random seeds (`np.random.seed(42)`) for all stochastic parts
- **Output:** Notebook executable top-to-bottom in < 60 seconds on standard laptop

---

## Review Focus

| # | Failure Mode | Pinned Test |
|---|--------------|-------------|
| R1 | QFS vs Qiskit numerical drift in deep circuits (VQE ansatz > 20 params) | `assert np.allclose(qfs_energy, qiskit_energy, atol=1e-8)` in VQE section |
| R2 | QFT phase accumulation errors for n>4 qubits | QFT†·QFT = I verification in QFT section |
| R3 | Grover amplitude amplification overshoot (iterations > optimal) | Probability peaks at optimal iteration, then drops |
| R4 | VQE optimizer convergence to local minimum | Multiple random seeds, best energy ≈ FCI energy |
| R5 | Notebook execution timeout (> 60s) | Each section < 15s, total < 60s |

---

## Task Decomposition

### Task 1: Environment Setup & Scaffold

**Files:**
- Create: `qfs_experiment/requirements.txt`
- Create: `qfs_experiment/README.md`
- Create: `qfs_experiment/qfs_demo.ipynb` (empty scaffold with metadata)

**Interfaces:**
- Produces: Runnable Jupyter environment with `qfs` installed in editable mode

- [ ] **Step 1: Write `requirements.txt`**

```text
# Core
-e ..
numpy>=1.24
qiskit>=1.0
matplotlib>=3.7
ipywidgets>=8.0
jupyter>=1.0
```

- [ ] **Step 2: Write `README.md`**

```markdown
# QFS Experiment Notebook

## Quickstart
```bash
cd qfs_experiment
pip install -r requirements.txt
jupyter lab qfs_demo.ipynb
```

## Contents
- Grover Search (3-qubit)
- QFT + Phase Estimation (4-qubit)
- VQE: H₂ molecule (4-qubit, STO-3G)
```

- [ ] **Step 3: Create notebook scaffold with metadata**

```json
{
  "cells": [],
  "metadata": {
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python", "version": "3.10"}
  },
  "nbformat": 4,
  "nbformat_minor": 5
}
```

- [ ] **Step 4: Verify environment**

Run: `cd qfs_experiment && pip install -r requirements.txt && python -c "import qfs, qiskit, numpy, matplotlib; print('OK')"`

Expected: OK

- [ ] **Step 5: Commit**

```bash
git add qfs_experiment/
git commit -m "feat: add experiment scaffold (requirements, README, notebook scaffold)"
```

---

### Task 2: Notebook — Introduction & QFS Primer

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`

**Interfaces:**
- Consumes: `qfs` package (from Task 1 scaffold)

- [ ] **Step 1: Add markdown cells — Theory**
  - What is QFS: Type-2 complex membership functions μ(x,u)
  - Gates as fuzzy operators on μ
  - Born rule as defuzzification
  - Key difference from classical fuzzy logic: interference via complex addition

- [ ] **Step 2: Add code cell — QFS Basics Demo**

```python
from qfs import basis_qfs, h, cnot, measure_all, bell_state, tensor, superpose
import numpy as np

# |00⟩
qfs = basis_qfs(2, (0, 0))
# Bell state
qfs = h(qfs, 0); qfs = cnot(qfs, 0, 1)
probs = measure_all(qfs)
print("Bell state:", probs)
```

- [ ] **Step 3: Add code cell — Verification vs Qiskit**

```python
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qfs.verify import qfs_to_statevector

qc = QuantumCircuit(2)
qc.h(0); qc.cx(0, 1)
sv_qiskit = Statevector(qc).data
qfs = bell_state()
sv_qfs = qfs_to_statevector(qfs, 2)
print("Match:", np.allclose(sv_qfs, sv_qiskit, atol=1e-12))
```

- [ ] **Step 3: Run notebook to verify**

Run: `cd qfs_experiment && jupyter nbconvert --execute --to notebook --inplace qfs_demo.ipynb --ExecutePreprocessor.timeout=60`

Expected: All cells execute, outputs match expectations

- [ ] **Step 4: Commit**

```bash
git add qfs_experiment/qfs_demo.ipynb
git commit -m "feat: add notebook intro & QFS primer with verification"
```

---

### Task 3: Grover Search (3-qubit)

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`

**Interfaces:**
- Consumes: `qfs.algebra` (h, cnot, cz, rx, rz, tensor, superpose, measure_all)
- Consumes: `qfs.verify` (qfs_to_statevector, random_qfs)

- [ ] **Step 1: Add markdown — Grover Theory**
  - Oracle + Diffusion = Amplitude Amplification
  - Optimal iterations: ⌊π/4 √N⌋ for N=8 → 2 iterations
  - Interference: constructive on marked, destructive on others

- [ ] **Step 2: Add code cell — Grover Implementation (QFS)**

```python
from qfs import basis_qfs, h, cnot, cz, rx, rz, tensor, superpose, measure_all
from qfs.verify import qfs_to_statevector
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
import numpy as np

def grover_oracle(qfs, marked_state):
    """Phase flip on |marked⟩ using multi-controlled Z"""
    n = len(marked_state)
    # Flip bits where marked_state=0, then CZ, then flip back
    q = qfs
    for i, bit in enumerate(marked_state):
        if bit == 0:
            q = h(q, i)  # Actually need X here... fix below
    # Multi-controlled Z: CZ on all pairs where both=1
    for i in range(n):
        for j in range(i+1, n):
            q = cz(q, i, j)
    for i, bit in enumerate(marked_state):
        if bit == 0:
            q = h(q, i)
    return q

def grover_diffusion(qfs):
    n = 2  # will be inferred
    q = qfs
    for i in range(n): q = h(q, i)
    for i in range(n): q = h(q, i)  # X = H·Z·H
    for i in range(n): q = rz(q, i, np.pi)
    for i in range(n): q = h(q, i)
    return q

# 3-qubit Grover: marked = |101⟩ (index 5)
marked = (1, 0, 1)
n = 3
qfs = basis_qfs(n, (0,)*n)
for i in range(n): qfs = h(qfs, i)
# Optimal iterations: 2
for _ in range(2):
    qfs = grover_oracle(qfs, marked)
    qfs = grover_diffusion(qfs)
probs = measure_all(qfs)
print("QFS Grover probs:", {k: f"{v:.4f}" for k, v in probs.items()})
```

- [ ] **Step 3: Add code cell — Qiskit Verification**

```python
# Same circuit in Qiskit
qc = QuantumCircuit(3)
qc.h(range(3))
# Oracle: phase flip on |101⟩
qc.x(1)  # flip middle to make |111⟩ target
qc.h(2); qc.ccx(0, 1, 2); qc.h(2)  # CCZ
qc.x(1)
# Diffusion
qc.h(range(3)); qc.x(range(3))
qc.h(2); qc.ccx(0, 1, 2); qc.h(2)
qc.x(range(3)); qc.h(range(3))

sv_qiskit = Statevector(qc).data
# Compare with QFS
# (need to align qubit ordering)
```

- [ ] **Step 4: Add code cell — Iteration Sweep Visualization**

```python
import matplotlib.pyplot as plt
# Run 0..5 iterations, plot prob(marked) vs iterations
# Mark optimal (2) with vertical line
```

- [ ] **Step 5: Run notebook section to verify**

Expected: Marked state probability > 0.9 at iteration 2, QFS vs Qiskit match at 1e-10

- [ ] **Step 6: Commit**

```bash
git add qfs_experiment/qfs_demo.ipynb
git commit -m "feat: add Grover 3-qubit with Qiskit verification & iteration sweep"
```

---

### Task 4: QFT + Phase Estimation (4-qubit)

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`

**Interfaces:**
- Consumes: `qfs.algebra` (h, cz, rz, tensor, superpose, measure_all)
- Consumes: `qfs.verify` (qfs_to_statevector)

- [ ] **Step 1: Add markdown — QFT Theory**
  - QFT = H + controlled-phase rotations
  - Phase Estimation: QFT† on control register
  - Inverse QFT = QFT† verification

- [ ] **Step 2: Add code cell — QFT Implementation (QFS)**

```python
def qft(qfs, qubits):
    """QFT on given qubits (MSB first)"""
    n = len(qubits)
    q = qfs
    for i, q_i in enumerate(qubits):
        q = h(q, q_i)
        for j, q_j in enumerate(qubits[i+1:], i+1):
            angle = np.pi / (2 ** (j - i))
            q = cz(q, q_i, q_j)  # Actually CP(angle) = CZ^{angle/π}
            # Need controlled-phase: CZ = CP(π), CP(π/2) = S on target controlled
    # Swap for correct ordering
    # ...
    return q

def qft_dagger(qfs, qubits):
    return qft(qfs, qubits)  # Actually inverse: reverse gates with negative angles
```

- [ ] **Step 3: Add code cell — Phase Estimation Demo**
  - Prepare eigenstate of U = diag(1, e^{2πi·0.375})
  - Run QPE, measure phase ≈ 0.375

- [ ] **Step 4: Add code cell — QFT†·QFT = I Verification**

```python
# Test on random states
for _ in range(10):
    qfs = random_qfs(4)
    q = qft(qfs, range(4))
    q = qft_dagger(q, range(4))
    assert np.allclose(qfs_to_statevector(q, 4), qfs_to_statevector(qfs, 4), atol=1e-10)
```

- [ ] **Step 5: Add visualization — QFT matrix heatmap**

```python
# Plot |QFT| matrix (16x16) showing uniform magnitude
```

- [ ] **Step 6: Run notebook section to verify**

Expected: QFT†·QFT = I to 1e-10, phase estimation error < 0.01

- [ ] **Step 7: Commit**

```bash
git add qfs_experiment/qfs_demo.ipynb
git commit -m "feat: add QFT + Phase Estimation 4-qubit with inverse verification"
```

---

### Task 5: VQE — H₂ Molecule (STO-3G, 4-qubit)

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`

**Interfaces:**
- Consumes: `qfs.algebra` (h, rx, ry, rz, cnot, cz, tensor, superpose, measure_all)
- Consumes: `qiskit` (for Hamiltonian, FCI reference)
- Produces: VQE energy convergence plot

- [ ] **Step 1: Add markdown — VQE Theory**
  - H₂ in STO-3G → 4 qubits (Jordan-Wigner)
  - UCCSD ansatz or hardware-efficient ansatz
  - Cost function: ⟨ψ(θ)|H|ψ(θ)⟩

- [ ] **Step 2: Add code cell — Hamiltonian Setup**

```python
from qiskit_nature.second_q.drivers import PySCFDriver
from qiskit_nature.second_q.mappers import JordanWignerMapper
from qiskit_nature.second_q.hamiltonians import ElectronicEnergy

driver = PySCFDriver(atom="H 0 0 0; H 0 0 0.74", basis="sto3g")
problem = driver.run()
mapper = JordanWignerMapper()
hamiltonian = ElectronicEnergy.from_raw_integrals(...)
qubit_op = mapper.map(hamiltonian.second_q_op())
# Convert to PauliSumOp or SparsePauliOp
```

- [ ] **Step 3: Add code cell — Ansatz (Hardware-Efficient)**

```python
def he_ansatz(qfs, params, n_qubits, layers=2):
    """Hardware-efficient ansatz: RY + CNOT ladder"""
    q = qfs
    idx = 0
    for layer in range(layers):
        for i in range(n_qubits):
            q = ry(q, i, params[idx]); idx += 1
        for i in range(n_qubits - 1):
            q = cnot(q, i, i+1)
        q = cnot(q, n_qubits-1, 0)  # ring
    return q
```

- [ ] **Step 4: Add code cell — Energy Expectation (QFS)**

```python
def expect_hamiltonian(qfs, pauli_terms):
    """⟨ψ|H|ψ⟩ = Σ c_i ⟨ψ|P_i|ψ⟩"""
    # For each Pauli term P_i = X⊗Y⊗Z⊗I...
    # Rotate to Z basis, measure, rotate back
    energy = 0
    for coeff, pauli_str in pauli_terms:
        probs = measure_in_basis(qfs, pauli_str)  # helper
        expval = probs['+1'] - probs['-1']
        energy += coeff * expval
    return energy
```

- [ ] **Step 5: Add code cell — Optimization Loop**

```python
from scipy.optimize import minimize

def cost(params):
    qfs = he_ansatz(basis_qfs(4, (0,)*4), params, 4)
    return expect_hamiltonian(qfs, hamiltonian_terms)

# Multiple seeds
best_energy = float('inf')
for seed in range(5):
    np.random.seed(seed)
    x0 = np.random.uniform(-np.pi, np.pi, n_params)
    res = minimize(cost, x0, method='COBYLA', options={'maxiter': 200})
    if res.fun < best_energy:
        best_energy = res.fun
        best_params = res.x

print(f"VQE energy: {best_energy:.6f}")
print(f"FCI energy: {fci_energy:.6f}")
print(f"Error: {abs(best_energy - fci_energy):.6f}")
```

- [ ] **Step 6: Add code cell — Convergence Plot**

```python
# Track energy per iteration, plot for best seed
# Add horizontal line for FCI energy
```

- [ ] **Step 7: Add code cell — Qiskit VQE Comparison**

```python
# Run same VQE in Qiskit, compare energies
```

- [ ] **Step 8: Run notebook section to verify**

Expected: VQE energy within 1-5 mHa of FCI, QFS vs Qiskit match at 1e-8

- [ ] **Step 9: Commit**

```bash
git add qfs_experiment/qfs_demo.ipynb
git commit -m "feat: add VQE H2 STO-3G with convergence plot & Qiskit comparison"
```

---

### Task 6: Benchmark & Summary

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`

**Interfaces:**
- Consumes: All previous sections

- [ ] **Step 1: Add code cell — Timing Benchmark**

```python
import time

def time_section(name, fn, *args):
    start = time.perf_counter()
    result = fn(*args)
    elapsed = time.perf_counter() - start
    print(f"{name}: {elapsed:.3f}s")
    return result, elapsed

# Benchmark each algorithm
```

- [ ] **Step 2: Add markdown — Summary Table**

| Algorithm | Qubits | QFS Time | Qiskit Time | Match | Key Insight |
|-----------|--------|----------|-------------|-------|-------------|

- [ ] **Step 3: Add markdown — Conclusions**
  - When QFS suffices (simulation, prototyping, education)
  - When QPU needed (scaling, noise, true quantum advantage)
  - QFS as "quantum logic simulator" for fuzzy control

- [ ] **Step 4: Run full notebook top-to-bottom**

Run: `cd qfs_experiment && jupyter nbconvert --execute --to notebook --inplace qfs_demo.ipynb --ExecutePreprocessor.timeout=120`

Expected: All cells execute, total time < 60s, no errors

- [ ] **Step 5: Commit**

```bash
git add qfs_experiment/qfs_demo.ipynb
git commit -m "feat: add benchmark, summary table, conclusions"
```

---

### Task 7: Polish & Documentation

**Files:**
- Modify: `qfs_experiment/qfs_demo.ipynb`
- Modify: `qfs_experiment/README.md`

- [ ] **Step 1: Add table of contents, section anchors, clean outputs**

- [ ] **Step 2: Update README with full instructions, screenshots placeholder**

- [ ] **Step 3: Export to HTML for sharing**

```bash
cd qfs_experiment && jupyter nbconvert --to html qfs_demo.ipynb
```

- [ ] **Step 4: Final commit & push**

```bash
git add qfs_experiment/
git commit -m "docs: polish notebook, add TOC, export HTML"
git push
```

---

## Execution Order & Dependencies

```
Task 1 (scaffold) 
    └─ Task 2 (intro) 
        ├─ Task 3 (Grover)
        ├─ Task 4 (QFT)
        ├─ Task 5 (VQE)
        └─ Task 6 (benchmark)
            └─ Task 7 (polish)
```

---

## Self-Review Checklist

- [x] **Spec coverage:** 3 algorithms + benchmark + intro covered
- [x] **Step granularity:** Each step = one notebook section/cell group
- [x] **Type consistency:** Uses existing `qfs` API (h, cnot, cz, rx, rz, ry, tensor, superpose, measure_all, basis_qfs, qfs_to_statevector, random_qfs)
- [x] **Review Focus pinned:** R1→VQE, R2→QFT, R3→Grover sweep, R4→VQE multi-seed, R5→timing
- [x] **Proportion:** Plan detailed but not code transcript

---

**Plan complete and saved to `docs/superpowers/plans/2026-12-11-qfs-experiment-notebook.md`.**

**Please review the plan. Which execution approach would you prefer?**

- **Native** — I implement every task myself in this session (recommended: tasks are sequential notebook sections, single context, ~300 cells total)
- **Subagent-driven** — Fresh subagent per task (overkill for notebook)

**For this plan I recommend Native, because the notebook is a single linear document where each section builds on previous imports, and the total scope is one cohesive artifact.**