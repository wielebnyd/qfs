# QFS Experiment Notebook

## Quickstart
```bash
cd qfs_experiment
pip install -r requirements.txt
jupyter lab qfs_demo.ipynb
```

## Contents
- **Grover Search** (3-qubit) — amplitude amplification with Qiskit verification
- **QFT + Phase Estimation** (4-qubit) — inverse QFT verification, phase estimation demo
- **VQE: H₂ molecule** (4-qubit, STO-3G) — hardware-efficient ansatz, convergence to FCI energy

## Requirements
- Python 3.10+
- qfs (local package, installed via `-e ..`)
- qiskit>=1.0, numpy, matplotlib, ipywidgets, jupyter, scipy