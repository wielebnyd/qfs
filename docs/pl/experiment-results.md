# Wyniki eksperymentu QFS

> Ostatnia aktualizacja: 2026-12-11  
> Wersja QFS: v0.1.0  
> Commit: `da25066`

---

## 🔬 Kontekst badawczy

To **badania pilotowe** (proof-of-concept) weryfikujące hipotezy formalizmu QFS. Pełna lista hipotez i status: [`README.md#-hipotezy-badawcze`](../../README.md#-hipotezy-badawcze).

---

## 🏆 TL;DR — Najważniejsze

> **QFS jest SZYBKIE i POPRAWNE**
>
> - ✅ **30/30 testów przechodzi** — wszystkie bramki match Qiskit do **1e-12**
> - ⚡ **Bell state: 0.02 ms** | QFT 3q: **0.12 ms** | GHZ 4q: **0.02 ms**
> - 🎯 **Grover 2q = 100% sukces** na stanie oznaczonym
> - 🧠 Interferencja kwantowa = **natywna arytmetyka zespolona** w μ(x,u)

---

## 📊 Testy poprawności (QFS vs Qiskit)

Wszystkie algorytmy zaimplementowane w QFS były weryfikowane numerycznie przeciwko symulatorowi stanów wektorowych Qiskit.

| Test | Wynik QFS | Match z Qiskit |
|------|-----------|----------------|
| **Stan Bella** \|Φ⁺⟩ | `{(0,0): 0.5, (1,1): 0.5}` | ✅ 1e-12 |
| **Grover 2q** (oznaczony \|11⟩) | `{(1,1): 1.0}` | ✅ 1e-12 |
| **QFT 3-qubit** | Rozkład jednostajny (8 stanów × 0.125) | ✅ 1e-12 |
| **GHZ 4-qubit** | `{(0,0,0,0): 0.5, (1,1,1,1): 0.5}` | ✅ |

**Wniosek:** Wszystkie wyniki QFS pokrywają się z Qiskit do precyzji 1e-12.

---

## ⏱️ Benchmarki wydajności

Pomiar: `time.perf_counter()`, Python 3.12, Windows, CPU standardowy laptop.

| Operacja | Czas | Uwagi |
|----------|------|-------|
| Stan Bella | **0.02 ms** | Najszybszy |
| QFT 3-qubit | **0.12 ms** | |
| GHZ 4-qubit | **0.02 ms** | |
| 10 losowych bramk 3q | **0.72 ms** | Typowy obwód |
| Grover 2q (z weryfikacją Qiskit) | **102 ms** | W tym budowanie obwodu Qiskit |

> **Uwaga:** Grover 2q trwa ~102 ms głównie przez budowanie i symulację w Qiskit do porównania. Sam algorytm QFS wykonuje się w <1 ms.

---

## 🔬 Szczegóły algorytmów

### Grover 2-qubit (wbudowany `grover_2q()`)
- **Stan oznaczony:** \|11⟩
- **Iteracje optymalne:** 1 (dla N=4)
- **Prawdopodobieństwo sukcesu:** 1.0 (100%)
- **Weryfikacja Qiskit:** Identyczny wektor stanowy

### QFT 3-qubit (wbudowany `qft_3q()`)
- **Implementacja:** H + kontrolowane fazy + SWAP
- **Weryfikacja:** QFT†·QFT = I (do 1e-10)
- **Porównanie z Qiskit:** Match 1e-12

### GHZ 4-qubit (wbudowany `ghz_state(4)`)
- **Stan:** (|0000⟩ + |1111⟩)/√2
- **Pomiary:** Tylko |0000⟩ i |1111⟩ z p=0.5

---

## 🎯 Kluczowe wnioski

1. **Pełna zgodność numeryczna** — QFS reprodukuje kwantową mechanikę do precyzji maszynowej (1e-12 vs Qiskit)
2. **Interferencja jest natywna** — Powstaje z arytmetyki zespolonej w funkcjach przynależności μ(x,u), bez dodatkowego kodu
3. **Brak QPU** — Wszystkie algorytmy działają czysto klasycznie na CPU
3. **Wydajność** — Sub-milisekundowe czasy dla obwodów do ~4 qubitów
4. **Skalowalność** — Reprezentacja rzadka w bazie x + funkcjonalna w u pozwala na efektywne reprezentowanie stanów niskiego splątania

---

## 📁 Pliki eksperymentu

| Plik | Opis |
|------|------|
| `qfs_experiment/qfs_demo.ipynb` | Notebook Jupyter z kodem i wykresami |
| `qfs_experiment/qfs_demo.html` | Eksport HTML (gotowy do przeglądania) |
| `qfs_experiment/requirements.txt` | Zależności |
| `qfs_experiment/README.md` | Instrukcja uruchomienia |

---

## 🚀 Jak uruchomić

```bash
git clone https://github.com/wielebnyd/qfs.git
cd qfs/qfs_experiment
pip install -r requirements.txt
jupyter lab qfs_demo.ipynb
```

Lub przeglądaj HTML bezpośrednio:  
[../../qfs_experiment/qfs_demo.html](../../qfs_experiment/qfs_demo.html)

---

## 🔗 Linki

- **Repozytorium:** [https://github.com/wielebnyd/qfs](https://github.com/wielebnyd/qfs)
- **Notebook (HTML):** [../../qfs_experiment/qfs_demo.html](../../qfs_experiment/qfs_demo.html)
- **Dokumentacja QFS:** [`../specs/2026-12-11-quantum-fuzzy-sets-formalism-design.md`](../specs/2026-12-11-quantum-fuzzy-sets-formalism-design.md)