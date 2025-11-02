# Contributing to ClassTop SDK

Thank you for your interest in contributing to ClassTop SDK!

## How to Contribute

### Reporting Issues

- Use the GitHub issue tracker
- Include SDK version, OS, and reproduction steps
- Provide minimal code examples

### Submitting Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Add tests if applicable
5. Ensure all tests pass
6. Commit your changes (`git commit -m 'Add amazing feature'`)
7. Push to the branch (`git push origin feature/amazing-feature`)
8. Open a Pull Request

### Code Style

**Python:**
- Follow PEP 8
- Use `black` for formatting
- Use `mypy` for type checking
- Add docstrings to all public APIs

**C++:**
- Follow Google C++ Style Guide
- Use `clang-format` for formatting
- Add Doxygen comments to all public APIs

### Testing

**Python:**
```bash
cd python
pip install -e ".[dev]"
pytest tests/
```

**C++:**
```bash
cd cpp/build
cmake .. -DCLASSTOP_SDK_BUILD_TESTS=ON
make
ctest
```

## Development Setup

### Python SDK Development

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in editable mode
cd python
pip install -e ".[dev]"

# Run tests
pytest

# Format code
black .
ruff check .
```

### C++ SDK Development

```bash
# Install dependencies
# Ubuntu/Debian:
sudo apt install cmake build-essential libprotobuf-dev protobuf-compiler libgrpc++-dev

# macOS:
brew install cmake protobuf grpc

# Build
cd cpp
mkdir build && cd build
cmake .. -DCLASSTOP_SDK_BUILD_EXAMPLES=ON -DCLASSTOP_SDK_BUILD_TESTS=ON
make
```

## Documentation

- Update documentation for any API changes
- Add examples for new features
- Keep README files up to date

## License

By contributing, you agree that your contributions will be licensed under the MPL-2.0 License.
