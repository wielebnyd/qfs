# Contributing to QFS

Thank you for your interest in contributing to Quantum Fuzzy Sets (QFS)!

## 🐛 Reporting Issues

Before opening an issue, please check if it already exists.

When reporting a bug, please include:
- Python version (`python --version`)
- QFS version (`pip show qfs`)
- Minimal code example reproducing the issue
- Expected vs actual behavior
- Full traceback if applicable

## 🔧 Development Setup

```bash
git clone https://github.com/wielebnyd/qfs.git
cd qfs
pip install -e .[test]
```

## ✅ Running Tests

```bash
# All tests
pytest tests/ -v

# Specific test file
pytest tests/test_algebra.py -v

# With coverage
pytest tests/ --cov=qfs --cov-report=html
```

## 📝 Code Style

We use `ruff` for linting and formatting:

```bash
# Check
ruff check qfs/ tests/

# Auto-fix
ruff check --fix qfs/ tests/
```

## 📦 Pull Request Process

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests and linting
5. Commit with descriptive messages
6. Push to your fork
6. Open a Pull Request

### PR Requirements
- All tests pass (30/30)
- No linting errors (`ruff check qfs/ tests/`)
- New code includes tests
- Documentation updated if needed
- CHANGELOG.md updated (see below)

## 📋 CHANGELOG

We maintain a [CHANGELOG.md](CHANGELOG.md). Please add an entry under `## [Unreleased]` for your changes.

Format:
```markdown
### Added
- New feature X

### Fixed
- Bug Y

### Changed
- Behavior Z
```

## 🧪 Pilot Research Context

This is **pilot research** (proof-of-concept). Please read the [README](README.md#-pilot-research-badania-pilotowe) for context on hypotheses and current limitations.

## 📧 Contact

For questions: [Open an issue](https://github.com/wielebnyd/qfs/issues) or contact the author.

---

**Thank you for contributing!** 🎉