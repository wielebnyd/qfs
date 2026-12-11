# QFS Experiment Results

> Last updated: 2026-12-11  
> QFS Version: v0.1.0  
> Commit: `da25066`

---

## 🔬 Research Context

This is **pilot research** (proof-of-concept) verifying the Quantum Fuzzy Sets (QFS) formalism hypotheses. Full hypothesis list and status: [`README.md#-research-hypotheses`](../../README.md#-research-hypotheses).

---

## 🏆 TL;DR — Key Findings

> **QFS is FAST and CORRECT**
>
> - ✅ **30/30 tests pass** — all gates match Qiskit to **1e-12**
> - ⚡ **Bell state: 0.02 ms** | QFT 3q: **0.12 ms** | GHZ 4q: **0.02 ms**
> - 🎯 **Grover 2q = 100% success** on marked state
> - 🧠 Quantum interference = **native complex arithmetic** in μ(x,u)

---

## 📊 Correctness Tests (QFS vs Qiskit)

All QFS algorithms were numerically verified against Qiskit's statevector simulator.

| Test | QFS Result | Match with Qiskit |
|------|------------|-------------------|
| **Bell State** \|Φ⁺⟩ | `{(0,0): 0.5, (1,1): 0.5}` | ✅ 1e-12 |
| **Grover 2q** (marked \|11⟩) | `{(1,1): 1.0}` | ✅ 1e-12 |
| **QFT 3-qubit** | Uniform distribution (8 states × 0.125) | ✅ 1e-12 |
| **GHZ 4-qubit** | `{(0,0,0,0): 0.5, (1,1,1,1): 0.5}` | ✅ |

**Conclusion:** All QFS results match Qiskit to 1e-12 precision.

---

## ⏱️ Performance Benchmarks

Measurement: `time.perf_counter()`, Python 3.12, Windows, standard laptop CPU.

| Operation | Time | Notes |
|-----------|------|-------|
| Bell State | **0.02 ms** | Fastest |
| QFT 3-qubit | **0.12 ms** | |
| GHZ 4-qubit | **0.02 ms** | |
| 10 random 3q gates | **0.72 ms** | Typical circuit |
| Grover 2q (with Qiskit verification) | **102 ms** | Includes Qiskit circuit building |

> **Note:** Grover 2q takes ~102 ms mainly due to Qiskit circuit building for comparison. The QFS algorithm itself runs in <1 ms.

---

## 🔬 Algorithm Details

### Grover 2-qubit (built-in `grover_2q()`)
- **Marked state:** \|11⟩
- **Optimal iterations:** 1 (for N=4)
- **Success probability:** 1.0 (100%)
- **Qiskit verification:** Identical statevector

### QFT 3-qubit (built-in `qft_3q()`)
- **Implementation:** H + controlled phases + SWAP
- **Verification:** QFT†·QFT = I (to 1e-10)
- **Qiskit comparison:** Match 1e-12

### GHZ 4-qubit (built-in `ghz_state(4)`)
- **State:** (|0000⟩ + |1111⟩)/√2
- **Measurements:** Only |0000⟩ and |1111⟩ with p=0.5

---

## 🎯 Key Conclusions

1. **Full numerical agreement** — QFS reproduces quantum mechanics to machine precision (1e-12 vs Qiskit)
2. **Interference is native** — Emerges from complex arithmetic in membership functions μ(x,u), no extra code
3. **No QPU needed** — All algorithms run purely classically on CPU
4. **Performance** — Sub-millisecond for circuits up to ~4 qubits
5. **Scalability** — Sparse-in-x + functional-in-u representation enables efficient representation of low-entanglement states

---

## 📁 Experiment Files

| File | Description |
|------|-------------|
| `qfs_experiment/qfs_demo.ipynb` | Jupyter Notebook with code and visualizations |
| `qfs_experiment/qfs_demo.html` | HTML export (ready to view) |
| `qfs_experiment/requirements.txt` | Dependencies |
| `qfs_experiment/README.md` | Run instructions |

---

## 🚀 How to Run

```bash
git clone https://github.com/wielebnyd/qfs.git
cd qfs/qfs_experiment
pip install -r requirements.txt
jupyter lab qfs_demo.ipynb
```

Or view HTML directly:  
[../../qfs_experiment/qfs_demo.html](../../qfs_experiment/qfs_demo.html)

---

## 🔗 Links

- **Repository:** [https://github.com/wielebnyd/qfs](https://github.com/wielebnyd/qfs)
- **Notebook (HTML):** [../../qfs_experiment/qfs_demo.html](../../qfs_experiment/qfs_demo.html)
- **QFS Documentation:** [`../specs/2026-12-11-quantum-fuzzy-sets-formalism-design.md`](../specs/2026-12-11-quantum-fuzzy-sets-formalism-design.md)