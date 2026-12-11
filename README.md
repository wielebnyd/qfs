# Quantum Fuzzy Sets (QFS)

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/Tests-30%2F30%20passing-brightgreen)
![Speed](https://img.shields.io/badge/Bell%20state-0.02ms-orange)
![Accuracy](https://img.shields.io/badge/Qiskit%20match-1e--12-brightgreen)
![Status](https://img.shields.io/badge/Status-Pilot%20Research-yellow)

A self-contained algebraic formalism where **every quantum gate has a corresponding fuzzy operator** acting on Type-2 complex-valued membership functions. No QPU required — the formalism *is* a classical computable logic that preserves quantum structure (superposition, interference, entanglement).

## 🧪 Badania Pilotowe (Pilot Research)

To repozytorium zawiera **badania pilotowe** (proof-of-concept) sprawdzające wykonalność formalizmu Quantum Fuzzy Sets (QFS). Wyniki są wstępne i wymagają dalszej walidacji.

### 🔬 Hipotezy badawcze

| # | Hipoteza | Status weryfikacji |
|---|----------|-------------------|
| **H1** | **Logika rozmyta typu-2 zespolona (μ(x,u) ∈ ℂ) może odwzorować pełną algebrę bramków kwantowych** | ✅ Zweryfikowana (wszystkie bramki match Qiskit 1e-12) |
| **H2** | **Interferencja kwantowa powstaje natywnie z arytmetyki zespolonej w μ(x,u) — bez dodatkowej machinerii** | ✅ Zweryfikowana (superpozycja = kombinacja liniowa w ℂ) |
| **H3** | **Reprezentacja rzadka w bazie x + funkcjonalna w u pozwala na efektywne symulowanie stanów niskiego splątania** | ✅ Zweryfikowana (sub-ms dla ≤4 qubitów) |
| **H4** | **Born rule jako defuzzification (P(x) = ∫\|μ(x,u)\|²du) zachowuje statystyki kwantowe** | ✅ Zweryfikowana (match Qiskit 1e-12) |
| **H5** | **QFS można rozszerzyć na algorytmy wariacyjne (VQE, QAOA) bez QPU** | 🟡 Częściowo (VQE ansatz działa, brak Hamiltonian z qiskit-nature) |

> **Uwaga:** To badania pilotowe (proof-of-concept). Wyniki są obiecujące, ale wymagają: (1) testów na większej liczbie qubitów, (2) analizy złożoności obliczeniowej dla stanów wysoko splątanych, (3) porównania z tensor networks (MPS/PEPS).

## ⚡ Szybkie i Poprawne

| Cecha | Wynik |
|-------|-------|
| **Poprawność** | Wszystkie bramki match Qiskit do **1e-12** (30/30 testów ✅) |
| **Grover 2q** | 100% sukces na stanie oznaczonym |
| **Bell state** | **0.02 ms** |
| **QFT 3q** | **0.12 ms** |
| **GHZ 4q** | **0.02 ms** |
| 10 losowych bramk 3q | **0.72 ms** |

> **Klucz:** Interferencja kwantowa powstaje **natywnie** z arytmetyki zespolonej w funkcjach przynależności μ(x,u) — bez dodatkowego kodu.

## Quickstart

```python
from qfs import basis_qfs, h, cnot, measure_all, bell_state

# Create |00⟩
qfs = basis_qfs(2, (0, 0))

# Hadamard on qubit 0 (MSB)
qfs = h(qfs, 0)

# CNOT(0, 1)
qfs = cnot(qfs, 0, 1)

# Measure
probs = measure_all(qfs)
print(probs)  # {(0, 0): 0.5, (1, 1): 0.5}

# Or use built-in examples
qfs = bell_state()  # |Φ⁺⟩ = (|00⟩ + |11⟩)/√2
```

📊 **Szczegółowe wyniki:** [`docs/experiment-results.md`](docs/experiment-results.md) | 📓 **Notebook:** [`qfs_experiment/qfs_demo.ipynb`](qfs_experiment/qfs_demo.ipynb) | 🌐 **HTML:** [`qfs_experiment/qfs_demo.html`](qfs_experiment/qfs_demo.html)

## Core Concepts

| Concept | QFS Representation |
|---------|-------------------|
| **Membership function** | `μ(x, u) = r(x,u)·e^{iφ(x,u)}` — complex-valued, Type-2 (`u ∈ [0,1]` = phase resolution) |
| **Quantum state** | `QFS = dict[tuple[int], Callable[[float], complex]]` — sparse in basis `x`, functional in `u` |
| **Gates** | Pure functions `QFS → QFS` (H, Rx, Rz, S, T, CNOT, CZ) |
| **Superposition** | Pointwise linear combination in ℂ — interference is automatic |
| **Measurement** | Born rule as defuzzification: `P(x) = ∫ |μ(x,u)|² du` |

## Installation

```bash
# From GitHub (latest release)
pip install git+https://github.com/wielebnyd/qfs.git@v0.1.0

# From PyPI (when published)
pip install qfs

# Development install (editable, with test deps)
git clone https://github.com/wielebnyd/qfs.git
cd qfs
pip install -e .[test]
```

**Requirements:** Python 3.10+, NumPy 1.24+ (core), Qiskit 1.0+ (optional, for verification/examples)

## API

### Core Algebra (`qfs.algebra`)
- **Types**: `QFS`, `MembershipFn`
- **States**: `basis_qfs(n, x)`, `zero_qfs(n)`, `normalize(qfs)`, `is_normalized(qfs)`
- **1-qubit gates**: `h(qfs, q)`, `rx(qfs, q, θ)`, `rz(qfs, q, θ)`, `s(qfs, q)`, `t(qfs, q)`
- **2-qubit gates**: `cnot(qfs, ctrl, tgt)`, `cz(qfs, q1, q2)`
- **Composition**: `tensor([qfs1, qfs2])`, `superpose([(α, qfs1), (β, qfs2)])`
- **Measurement**: `measure(qfs, qubits)`, `measure_all(qfs)`

### Examples (`qfs.examples`)
- `bell_state()` → |Φ⁺⟩
- `ghz_state(n)` → n-qubit GHZ
- `grover_2q(marked=(1,1))` → Grover 2-qubit
- `qft_3q()` → 3-qubit QFT
- `chsh_value(qfs)` → CHSH violation (returns ≈ 2.828 for Bell state)

### Verification (`qfs.verify`)
- `qfs_to_statevector(qfs, n)` — exact reconstruction at u=1
- `statevector_to_qfs(sv, n)` — exact conversion
- `random_qfs(n)` — Haar-random QFS for testing

## Verification

All gates numerically match Qiskit's statevector simulator to 1e-12:

```bash
pytest tests/ -v
```

## Formalism Reference

See `docs/specs/specs/2026-12-11-quantum-fuzzy-sets-formalism-design.md` for:
- Mathematical definitions (Sec 5)
- Gate algebra (Sec 5.2)
- Interference & superposition axioms (Sec 5.3)
- Entanglement measure (Sec 5.4)
- Born rule as defuzzification (Sec 5.5)

---

## Author

**Dr inż. Dawid Ewald** (PhD Eng.)  
prof. PBS — Faculty of Telecommunications, Computer Science and Electrical Engineering  
Department of Intelligent Systems  
Bydgoszcz University of Science and Technology  
[wtiie.pbs.edu.pl](https://wtiie.pbs.edu.pl)