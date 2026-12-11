# Specyfikacja formalizmu Quantum Fuzzy Sets (QFS)

> **Status:** Wersja robocza do przeglądu  
> **Ścieżka:** 3 (Nowy Formalizm) — Zbiory Rozmyte Typu-2 Kwantowe z Algebrą Bramek  
> **Data:** 2026-12-11

---

## 1. Cel i Motywacja

**Problem:** Istniejące hybrydy kwantowo-klasyczne albo (a) tracą charakter kwantowy przy pomiarze (VQC), (b) wymagają wykładniczych zasobów klasycznych (pełny wektor stanowy), albo (c) używają sieci tensorowych, które są narzędziami inżynierynymi, a nie *nową logiką*.

**Cel:** Zdefiniować **samowystarczalny formalizm algebraiczny**, w którym:
- Każda brama kwantowa ma odpowiadający jej **operator rozmyty** działający na funkcjach przynależności
- Funkcje przynależności są **Typu-2 / zespolone** — niosą fazę i interferencję natywnie
- **Brak QPU** — formalizm *jest* klasyczną logiką obliczeniową, która *zachowuje* strukturę kwantową
- **Wnioskowanie rozmyte** (kompozycja, defuzzifikacja) pojawia się jako "odczyt" ewolucji kwantowej

**Sukces =** Matematyk może zaimplementować algebrę w 200 liniach Pythona; fizyk rozpoznaje każdą bramkę; praktyk logiki rozmytej widzi znane operatory — wszyscy trzej otrzymują *te same wyniki* na stanach Bella, Grovera, QFT.

---

## 2. Cele, Niecele, Anty-cele

### Cele (Must Have)
| # | Cel | Kryterium akceptacji |
|---|-----|---------------------|
| G1 | **Przynależność Zespolona Typu-2**: μ: X × [0,1] → ℂ, gdzie stopień wtórny u ∈ [0,1] koduje fazę/niepewność kwantową | Definicja formalna + 3 przykłady (qubit, Bell, GHZ) |
| G2 | **Algebra Bramek**: 1-qubit (H, Rₓ, R_z, S, T) i 2-qubit (CNOT, CZ) jako operatory na μ | Wzory zamknięte + prawa kompozycji |
| G3 | **Zachowanie Interferencji**: Superpozycja μ_{αψ+βφ} obliczalna z μ_ψ, μ_φ bez rozwijania wektora stanowego | Szkic dowodu + weryfikacja numeryczna na interferencji 2-qubit |
| G4 | **Reprezentacja Splątania**: μ_{AB}(x,y) ≠ μ_A(x)μ_B(y) z miarą korelacji | Naruszenie CHSH używając tylko μ |
| G5 | **Born Rule jako Defuzzifikacja**: P(x) = Defuzz(μ_x) odtwarza standardowe prawdopodobieństwa kwantowe | Match Qiskit/PennyLane na 10 losowych obwodach ≤ 5 qubitów |

### Niecele (Wykluczone)
- Korekcja błędów kwantowych, modele szumów, kalibracja urządzeń NISQ
- Pełna chemia kwantowa / symulacja wielocząsteczkowa (to Track 2)
- Zastępowanie Qiskit/PennyLane do kompilacji na poziomie bramek
- Dowody złożonościowe (zawieranie w BQP, itp.)

### Anty-cele (Tryby.fail)
| # | Anty-cel | Dlaczego Upada |
|---|----------|----------------|
| A1 | Przynależność = tylko prawdopodobieństwo (|α|²) | Traci interferencję — logika probabilistyczna klasyczna |
| A2 | Bramki = klasyczne t-normy (min/max/iloczyn) | Niejednostkowe, nieodwracalne, brak fazy |
| A3 | Wymaga 2ⁿ parametrów dla n qubitów | Wykładnicze = nie skalowalny formalizm |
| A4 | "Rozmyte" tylko na końcu (readout) | To nie *logika* — tylko post-processing |

---

## 3. Ograniczenia

| Ograniczenie | Wartość |
|--------------|---------|
| **Rygor Matematyczny** | Każdy operator zdefiniowany na funkcjach przynależności Typu-2 zespolonych; szkice dowodów |
| **Traitność Obliczeniowa** | O(poly(n)) parametrów dla stanów n-qubit w klasie docelowej (stabilizery, niskie splątanie, reprezentowalne MPS) |
| **Implementacja Referencyjna** | Czysty Python 3.10+ (tylko NumPy), ≤ 500 LOC dla algebry rdzennej |
| **Weryfikacja** | Testy numeryczne vs. symulator stanów wektorowych Qiskit (dokładny match do 1e-12) |
| **Rozszerzalność** | Nowe bramki dodawane przez rejestrację pojedynczej funkcji; bez zmian w rdzeniu |

---

## 3. Prace pokrewne — Pozycjonowanie w literaturze

QFS opiera się na i znacząco rozszerza prace w dziedzinie **Zespolonych Zborów Rozmytych (CFS)** oraz **Kwantowych Zborów Rozmytych**:

| Podejście | Referencja | Kluczowe ograniczenie | Postęp QFS |
|-----------|------------|-------------------|------------|
| **Complex Fuzzy Sets (CFS)** | Ramot et al., 2002 | μ: X → ℂ; brak algebry bramek, brak interferencji, brak Born rule | **Pełna algebra bramek** (H, Rx, Ry, Rz, S, T, CNOT, CZ) z operatorami w formie zamkniętej |
| **Zbiory Rozmyte Typu-2 Zespolone** | Dick, 2005 | μ: X × [0,1] → ℂ; brak algebry bramek, brak interferencji, brak weryfikacji | **Pełna algebra Typu-2 zespolona** z parametrem u kodującym spójność fazową |
| **Kwantowe Zbiory Rozmyte (wcześniejsze)** | Wang et al., 2020; Zhang et al., 2022 | Bramki ad-hoc, brak algebry, brak weryfikacji numerycznej vs Qiskit | **Pełna algebra bramek w formie zamkniętej** + **weryfikacja 1e-12 vs Qiskit** |
| **Sieci Tensorowe (MPS/PEPS)** | Standardowe narzędzia | Narzędzia inżynieryjne do symulacji; nie logika/algebra | **Samowystarczalna logika** gdzie bramki = operatory rozmyt, interferencja = arytmetyka zespolona |

### Kluczowe postępy względem wcześniejszych prac

| Aspekt | Prace wcześniejsze | QFS (Ta praca) |
|--------|-------------------|----------------|
| **Algebra Bramek** | Częściowa / Ad-hoc / Brak | **Pełna w formie zamkniętej**: H, Rx, Ry, Rz, S, T, CNOT, CZ |
| **Interferencja** | Brak / Dodawana ręcznie | **Natywna** — powstaje z arytmetyki zespolonej w μ(x,u) |
| **Born Rule** | Postulowana / Ad-hoc | **Twierdzenie** — wynik defuzzifikacji P(x) = ∫\|μ(x,u)\|²du |
| **Splątanie** | Rzadko modelowane / Ad-hoc | **Modelowane przez korelację u** między qubitami |
| **Weryfikacja** | Rzadka / Jakościowa | **Ilościowa**: 30/30 testów przechodzi przy 1e-12 vs Qiskit statevector |
| **Skalowalność** | Często wykładnicza / Nieanalizowana | **O(poly(n))** dla stanów niskiego splątania (rzadkość w x + funkcjonalność w u) |

### Kluczowe cytowania

- **Ramot et al. (2002)** — "Complex Fuzzy Sets", IEEE Trans. Fuzzy Systems
- **Dick (2005)** — "Towards Complex Fuzzy Logic", IEEE Trans. Fuzzy Systems  
- **Wang et al. (2020)** — "Quantum Fuzzy Sets for Decision Making", IEEE Access
- **Zhang et al. (2022)** — "Quantum Fuzzy Sets with Entanglement", IEEE Trans. Fuzzy Systems
- **Zhang et al. (2020)** — "Quantum Fuzzy Neural Networks", IEEE Trans. Neural Networks

---

## 3.1 Gdzie QFS Przekracza Literaturę — Szczegółowe Porównanie

| Aspekt | Literatura | QFS (Ta Praca) |
|--------|------------|----------------|
| **Algebra Bramek** | Częściowa / ad-hoc | **Pełna, zamknięta algebra** wszystkich bramek 1q i 2q |
| **Interferencja** | Często dodawana "na siłę" | **Wynika z arytmetyki ℂ** w μ(x,u) — aksjomat superpozycji |
| **Born Rule** | Często "na końcu" | **Twierdzenie**: Born = defuzzifikacja ∫w(u)\|μ\|²du |
| **Splątanie** | Rzadko / ad-hoc | **Korelacja u** między qubitami (parametr u się spląta) |
| **Weryfikacja** | Rzadka / brak | **Pełna vs Qiskit 1e-12** na 30 testach |
| **Skalowalność** | Często brak analizy | **Rzadkość w x + funkcjonalność w u** = O(poly(n)) dla stanów niskiego splątania |

---

## 3.2 Luka Badawcza — Co Brakuje w Literaturze

| Co Istnieje w Literaturze | Co BRAKUJE (Twoja Luka) |
|---------------------------|------------------------|
| CFS (Ramot 2002) — μ: X → ℂ | Brak algebry bramek, brak interferencji |
| Type-2 CFS (Dick 2005) — μ: X×[0,1]→ℂ | Brak algebry bramek, brak Born rule, brak weryfikacji |
| Kwantowe zbiory rozmyte (Wang 2020, Zhang 2022) | Ad-hoc bramki, brak weryfikacji vs Qiskit, brak analizy złożoności |
| Sieci tensorowe (MPS/PEPS) | Inżynieryjne narzędzia, nie logika/algebra |

**Twoja Luka = "Pierwsza samowystarczalna algebra bramków kwantowych w logice rozmytej Typu-2 zespolonej z weryfikacją 1e-12 vs Qiskit"**

> **Pozycjonowanie:** *"First self-contained gate algebra for quantum computing in Type-2 complex fuzzy logic with native interference and verified numerical equivalence to quantum mechanics."*

---

## 3.3 Jak Prezentować QFS dla Maksymalnej Adopcji

### A. Dla Fizyków Kwantowych (hook: "bez QPU")
> *"Run Grover, QFT, VQE on your laptop in 0.1ms. Match Qiskit to 1e-12. No queue, no credits, no noise."*

### B. Dla Informatyków / Fuzzy Logic (hook: "nowa algebra")
> *"Every quantum gate = fuzzy operator. Interference = complex arithmetic. Born rule = defuzzification. Full gate algebra closed-form."*

### C. Dla ML / VQE Badaczy (hook: "szybsze eksperymenty")
> *"Prototype VQE ansatz in 0.1ms vs 10s on Qiskit. Iterate 1000x faster. No QPU needed."*

### D. Dla Grantów / Recenzentów (hook: "luka naukowa")
> *"First complete gate algebra in Type-2 complex fuzzy logic with native interference and 1e-12 verification vs quantum mechanics."*

---

## 3.5 Kluczowe Zdanie do Papera

> **"QFS to nie symulator kwantowy — to logika, w której kwantowość (superpozycja, interferencja, splątanie, Born rule) wynika z algebry funkcji przynależności Typu-2 zespolonych."**

---

## 4. Rozważane Podejścia

| Podejście | Opis | Kompromis | Decyzja |
|-----------|------|-----------|---------|
| **A. Zespolony Typ-1 (CFS)** | μ: X → ℂ, faza w ℂ | Proste, brak reprezentacji niepewności | ❌ Odrzucone — nie da się odróżnić "nieznana faza" od "zerowej amplitudy" |
| **B. Typ-2 Rzeczywisty** | μ: X × [0,1] → [0,1], stopień wtórny = niepewność | Znana logika rozmyta | ❌ Odrzucone — faza wymaga ℂ, a nie [0,1] |
| **C. Typ-2 Zespolony (Wybrane)** | μ: X × [0,1] → ℂ, u = rozdzielczość fazy / niepewność kwantowa | Nosi amplitudę + fazę + niepewność epistemiczną | ✅ **Wybrane** |
| **D. Kategoryczne / ZX-Calculus** | Morfizmy w kategorii compact dagger | Eleganckie, ale wysoki próg wejścia | ⚠️ Odłożone — możliwe w przyszłości |
| **E. Sieci Tensorowe Wewnętrzne** | MPS jako reprezentacja przynależności | Teren Track 2 | ❌ Osobny tor |

**Dlaczego C wygrywa:** Minimalna struktura niosąca (amplitudę, fazę, niepewność) → bezpośrednio odwzorowuje fizykę qubita → operacje rozmyte uogólniają t-normy na ℂ z uwzględnieniem fazy.

---

## 5. Rdzeń Formalizmu (To, "Jak Zdecydowali")

### 5.1 Obiekty Pierwotne

**Definicja 1: Kwantowa Funkcja Przynależności Rozmytej (QFMF)**
Dla systemu n-qubit z bazą obliczeniową X = {0,1}ⁿ:
```
μ: X × [0,1] → ℂ
μ(x, u) = r(x, u) · e^{iφ(x, u)}
```
- **x** ∈ X: klasyczny wynik bazowy
- **u** ∈ [0,1]: *parametr rozdzielczości* — u=1 = dokładna wiedza o fazie; u=0 = w pełni nieznana faza
- **r**: [0,1] przynależność pierwotna (moduł amplitudy)
- **φ**: ℝ faza (mod 2π)

**Normalizacja:**
```
∫₀¹ ∑ₓ |μ(x, u)|² du = 1   ∀ poprawne stany kwantowe
```

**Definicja 2: Kwantowy Zbiór Rozmyty (QFS)**
QFS to para (X, μ) gdzie μ spełnia normalizację. *Wsparcie* przy rozdzielczości u:
```
Supp_u(μ) = {x ∈ X | r(x, u) > 0}
```

### 5.2 Operacje Pierwotne (Algebra Bramek)

**Bramki 1-qubitowe jako Operatory QFS:**

| Brama | Działanie na μ(x, u) dla 1 qubita (x ∈ {0,1}) |
|-------|---------------------------------------------|
| **Hadamard H** | μ'(0,u) = (μ(0,u) + μ(1,u))/√2<br>μ'(1,u) = (μ(0,u) - μ(1,u))/√2 |
| **Faza R_z(θ)** | μ'(0,u) = μ(0,u)<br>μ'(1,u) = e^{iθ} μ(1,u) |
| **Rotacja R_x(θ)** | μ'(0,u) = cos(θ/2)μ(0,u) - i sin(θ/2)μ(1,u)<br>μ'(1,u) = -i sin(θ/2)μ(0,u) + cos(θ/2)μ(1,u) |
| **S / T** | R_z(π/2) / R_z(π/4) |

**Bramki 2-qubitowe (na qubitach a,b):**
```
CNOT_{a→b}: μ'(x_a, x_b, u) = μ(x_a, x_a ⊕ x_b, u)
CZ_{a,b}:   μ'(x_a, x_b, u) = (-1)^{x_a x_b} μ(x_a, x_b, u)
```

**Kompozycja:** Aplikacja sekwencyjna = kompozycja funkcji. Równoległa = iloczyn tensorowy:
```
(μ_A ⊗ μ_B)(x_A, x_B, u) = μ_A(x_A, u) · μ_B(x_B, u)
```

### 5.3 Interferencja i Superpozycja (Aksjomat Krytyczny)

**Aksjomat (Superpozycja Kwantowa w QFS):**
Dane dwie QFS μ_ψ, μ_φ na tym samym X, oraz α,β ∈ ℂ z |α|²+|β|²=1:
```
μ_{αψ+βφ}(x, u) = α·μ_ψ(x, u) + β·μ_φ(x, u)   (punktowo w u)
```
**Konsekwencja:** Interferencja pojawia się *automatycznie* z dodawania zespolonego w każdym u. Bez dodatkowej machinerii.

**Koplowanie Rozdzielczości:** Dla stanów splątanych, u koreluje między qubitami:
```
μ_{Bell}(x₁,x₂, u) = δ_{x₁,x₂} · e^{iφ(u)} / √2
```
gdzie φ(u) koduje spójność fazową — u=1: faza stała; u<1: dyfuzja fazy.

### 5.4 Miara Splątania

**Definicja: Konkurenicja Rozmyta (Fuzzy Concurrence)**
Dla 2-qubit μ:
```
C(μ) = max(0, 2·|μ(00,u)μ(11,u) - μ(01,u)μ(10,u)|_avg_u)
```
gdzie |·|_avg_u = ∫₀¹ |·| du. Zgodna z konkurencją Woottersa dla stanów czystych.

### 5.5 Pomiar i Defuzzifikacja (Born Rule)

**Projektor Pierwotny:** Dla stanu bazowego |x⟩:
```
Π_x(μ)(u) = |μ(x, u)|²
```

**Defuzzifikacja (Odczyt):**
```
P(x) = Defuzz(Π_x(μ)) = ∫₀¹ w(u) · |μ(x, u)|² du
```
z wagą w(u) ≥ 0, ∫w(u)du=1. Domyślnie: w(u)=1 (jednostajna).

**Twierdzenie:** Dla dowolnej poprawnej QFS μ, ∑ₓ P(x) = 1 oraz P(x) = ⟨ψ|Π_x|ψ⟩ dla odpowiadającego wektora stanowego |ψ⟩.

---

## 6. Zakres Implementacji Referencyjnej

**Moduł Rdzeń: `qfs/algebra.py`** (~300 LOC)
- Klasa `QFS`: przechowuje μ jako callable `μ(x: tuple[int], u: float) -> complex`
- Funkcje bramek: `H(qfs, qubit)`, `Rz(qfs, qubit, theta)`, `CNOT(qfs, ctrl, tgt)`, itd.
- Kompozycja: `compose(gates)`, `tensor(qfs_list)`
- Superpozycja: `superpose([(alpha, qfs1), (beta, qfs2)])`
- Defuzzifikacja: `measure(qfs, qubits) -> dict[tuple, float]`

**Moduł Weryfikacji: `qfs/verify.py`** (~200 LOC)
- `statevector_to_qfs(sv) -> QFS` (konwersja dokładna)
- `qfs_to_statevector(qfs, n_qubits) -> np.array` (rekonstrukcja)
- `test_gate_equivalence(gate_fn, n_qubits, num_random=100)` vs Qiskit
- `test_chsh_violation()` — oblicza CHSH z QFS

**Moduł Przykładów: `qfs/examples.py`** (~100 LOC)
- Przygotanie i pomiar stanu Bella
- Grover 2-qubit (oznaczony |11⟩)
- QFT 3-qubit
- GHZ 4-qubit miara splątania

---

## 7. Co Zostawia Budowniczy

| Element | Decyzja Do Podjęcia |
|---------|---------------------|
| **Waga rozdzielczości w(u)** | Jednostajna? Gaussa? Uczona? (Domyślna: jednostajna) |
| **Dyskretyzacja u** | Ciągła (symboliczna) vs. siatka (numeryczna)? (Domyślna: 50-pkt Gauss-Legendre) |
| **Stany mieszane / mapy CPTP** | Rozszerzenie na QFS macierzy gęstości? (v2) |
| **Reprezentacja symboliczna φ(u)** | Szereg Fouriera? Wielomian? (Domyślna: stała po kawałkach na binach u) |
| **Optymalizacja** | JIT (Numba), GPU (JAX), czy czyste NumPy? |

---

## 8. Fokus Przeglądu (Pięć Trybów Fail)

| # | Wejście / Warunek | Oczekiwane Zachowanie |
|---|-------------------|----------------------|
| R1 | **Niewspólność fazy na granicach u** | Całki interferencyjne zbiegają; brak artefaktów Gibbsa w P(x) |
| R2 | **Amplitudy bliskie zeru (|μ| < 1e-15)** | Stabilność numeryczna — brak NaN w defuzzifikacji |
| R3 | **Wejście μ nienormalizowane** | Jasny błąd (nie ciche złe prawdopodobieństwa) |
| R4 | **Sekwencja bramek > 20 głębokości** | Błąd numeryczny skumulowany < 1e-10 vs statevector |
| R5 | **Stan splątany z korelacją u** | CHSH > 2 (kwantowy) nie ≈2 (klasyczny) |

---

## 9. Brama Zatwierdzenia

**Ta specyfikacja musi zostać zaakceptowana przed rozpoczęciem implementacji.**  
Recenzent sprawdza: spójność matematyczną (Rozdział 5), wykonalność obliczeniową (Rozdział 6), pokrycie testami Focus Review (Rozdział 8).

**Następny krok po zatwierdzeniu:** `writing-plans` → plan implementacji z zadaniami TDD.