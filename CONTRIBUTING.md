# Contributing to django-auditkit

Thank you for your interest in contributing to django-auditkit! This document provides guidelines and instructions for contributing.

## Development Workflow

We follow a **Pull Request (PR) based workflow**. All changes must go through PR review - no direct pushes to `main` or `develop` branches.

### Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Create a new branch for your feature or bug fix
4. Make your changes
5. Submit a Pull Request

### Setting Up Development Environment

```bash
# Clone your fork
git clone https://github.com/YOUR_USERNAME/django-auditkit.git
cd django-auditkit

# Install dependencies with uv
uv pip install -e ".[dev]"

# Run tests
pytest tests/

# Run linting
ruff check src/ tests/
ruff format src/ tests/

# Run type checking
basedpyright src/
```

### Making Changes

1. **Create a branch**: `git checkout -b feature/your-feature-name`
2. **Make your changes**: Edit code, add tests, update documentation
3. **Run tests locally**: Ensure all tests pass
4. **Commit your changes**: Use clear, descriptive commit messages
5. **Push to your fork**: `git push origin feature/your-feature-name`
6. **Create a Pull Request**: Submit PR against the `develop` branch

### Pull Request Requirements

All PRs must:

- [ ] Pass all CI checks (tests, linting, type checking)
- [ ] Include tests for new functionality
- [ ] Update documentation if needed
- [ ] Follow the existing code style
- [ ] Have a clear description of changes

### Code Style

We use:
- **ruff** for linting and formatting
- **basedpyright** for type checking
- Line length: 88 characters
- Double quotes for strings

### Commit Message Guidelines

Use clear, descriptive commit messages:

```
Add feature X for Y

- Detailed explanation of what changed
- Why it was necessary
- Any breaking changes or migration notes
```

### Reporting Issues

If you find a bug or have a feature request:

1. Check if the issue already exists
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Your environment (Python version, Django version)

### Security Issues

Please do not report security issues publicly. Instead, email security concerns to: pdigonzelli@gmail.com

## Code of Conduct

Be respectful and constructive in all interactions. We welcome contributors of all experience levels.

## Questions?

Feel free to open an issue for questions or join discussions in existing issues.

Thank you for contributing!
