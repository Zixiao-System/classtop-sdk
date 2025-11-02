# Changelog

All notable changes to ClassTop SDK will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.0.0] - 2025-11-02

### Added
- Initial release of ClassTop Plugin SDK
- Python SDK with full API support
  - Plugin base class with lifecycle hooks
  - PluginAPI interface for ClassTop features
  - Event system with pub/sub pattern
  - Type definitions using Pydantic
  - Exception classes for error handling
- C++ SDK with full API support
  - Plugin base class with lifecycle hooks
  - PluginAPI interface for ClassTop features
  - Type definitions for courses and schedules
  - Exception classes for error handling
  - CMake build system
- Protocol Buffers definitions for IPC
  - Plugin registration protocol
  - API call protocol
  - Event subscription protocol
  - Lifecycle management protocol
- Documentation
  - Python Quick Start Guide
  - C++ Quick Start Guide
  - API Reference
  - Example plugins
- Build scripts
  - Unix shell script (build.sh)
  - Windows PowerShell script (build.ps1)
- Example plugins
  - Hello World (Python)

### Features
- Multi-language support (Python and C++)
- Type-safe API with full IDE support
- Hot reload support with state persistence
- Event-driven architecture
- Cross-platform compatibility (Windows, macOS, Linux)
- Comprehensive error handling
- Plugin storage for persistent data
- Logging utilities

[Unreleased]: https://github.com/Zixiao-System/Classtop-SDK/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/Zixiao-System/Classtop-SDK/releases/tag/v1.0.0
