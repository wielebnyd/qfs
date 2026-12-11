# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added
- Bilingual documentation structure (English/Polish) in `docs/en/` and `docs/pl/`
- Pilot research context and 5 research hypotheses in README
- Comprehensive experiment results with benchmarks
- GitHub Actions CI for docs validation (markdown-link-check, markdownlint)

### Fixed
- Relative links in documentation now work on GitHub
- Grover algorithm implementation fixed for 2-qubit case

### Changed
- README restructured with pilot research disclaimer and hypotheses table
- Documentation restructured into `docs/en/` and `docs/pl/` directories
- Links updated to use relative paths

## [0.1.0] - 2026-12-11

### Added
- Core QFS algebra: Type-2 complex membership functions μ(x,u) ∈ ℂ
- Gate algebra: H, Rx, Ry, Rz, S, T, CNOT, CZ
- Superposition, tensor product, measurement (Born rule as defuzzification)
- Built-in examples: Bell state, GHZ, Grover 2q, QFT 3q, CHSH
- Verification module: Qiskit statevector comparison
- Experiment notebook with Grover, QFT, VQE ansatz, benchmarks
- Bilingual documentation (English/Polish)
- CI/CD pipeline with tests, linting, docs validation, package building

### Verified
- All 30 tests pass
- All gates match Qiskit statevector to 1e-12 precision
- Bell state: 0.02 ms, QFT 3q: 0.12 ms, GHZ 4q: 0.02 ms
- Grover 2q achieves 100% success on marked state |11⟩
- QFT†·QFT = I verified to 1e-10

---

## Release Format

### [MAJOR.MINOR.PATCH] - YYYY-MM-DD

#### Added
- New features

#### Changed
- Changes in existing functionality

#### Deprecated
- Soon-to-be removed features

#### Removed
- Removed features

#### Fixed
- Bug fixes

#### Security
- Vulnerability fixes