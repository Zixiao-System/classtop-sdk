# ClassTop Plugin SDK - Project Structure

This document provides an overview of the ClassTop Plugin SDK directory structure and file organization.

## Directory Structure

```
Classtop-SDK/
├── README.md                       # Main SDK documentation
├── LICENSE                         # MPL-2.0 license
├── CHANGELOG.md                    # Version history
├── CONTRIBUTING.md                 # Contribution guidelines
├── .gitignore                      # Git ignore patterns
├── build.sh                        # Unix build script
├── build.ps1                       # Windows build script
│
├── python/                         # Python SDK
│   ├── setup.py                    # Python package setup
│   ├── classtop_sdk/              # Main Python package
│   │   ├── __init__.py            # Package initialization
│   │   ├── plugin.py              # Base Plugin class
│   │   ├── api.py                 # PluginAPI interface
│   │   ├── types.py               # Type definitions (Pydantic models)
│   │   ├── exceptions.py          # Exception classes
│   │   └── events.py              # Event system
│   └── examples/                  # Python example plugins
│       └── hello_world/           # Hello World example
│           ├── plugin.py
│           ├── plugin.yaml
│           └── README.md
│
├── cpp/                           # C++ SDK
│   ├── CMakeLists.txt             # Main CMake configuration
│   ├── cmake/                     # CMake modules
│   │   └── ClassTopSDKConfig.cmake.in
│   ├── include/classtop/          # Public headers
│   │   ├── classtop.h            # Main header (includes all)
│   │   ├── plugin.h              # Base Plugin class
│   │   ├── plugin_api.h          # PluginAPI interface
│   │   ├── types.h               # Type definitions
│   │   └── exceptions.h          # Exception classes
│   ├── src/                       # Implementation files (empty - header-only)
│   └── examples/                  # C++ example plugins
│
├── proto/                         # Protocol Buffers definitions
│   └── classtop_plugin.proto     # IPC protocol definition
│
└── docs/                          # Documentation
    ├── python/                    # Python SDK docs
    │   └── QUICKSTART.md         # Python Quick Start Guide
    └── cpp/                       # C++ SDK docs
        └── QUICKSTART.md         # C++ Quick Start Guide
```

## File Descriptions

### Root Directory

- **README.md**: Main SDK documentation with installation and usage instructions
- **LICENSE**: Mozilla Public License 2.0
- **CHANGELOG.md**: Version history and release notes
- **CONTRIBUTING.md**: Guidelines for contributing to the SDK
- **.gitignore**: Git ignore patterns for Python, C++, and build artifacts
- **build.sh**: Unix/Linux/macOS build script
- **build.ps1**: Windows PowerShell build script

### Python SDK (`python/`)

**Package Files:**
- `__init__.py`: Package initialization, exports main classes
- `plugin.py`: Base `Plugin` class with lifecycle hooks
- `api.py`: `PluginAPI` interface for ClassTop features
- `types.py`: Pydantic models for Course, ScheduleEntry, etc.
- `exceptions.py`: Exception classes (PluginError, PermissionDeniedError, etc.)
- `events.py`: Event system with pub/sub pattern

**Setup:**
- `setup.py`: Python package configuration with dependencies

**Examples:**
- `examples/hello_world/`: Complete working example plugin

### C++ SDK (`cpp/`)

**Headers (`include/classtop/`):**
- `classtop.h`: Main include file
- `plugin.h`: Base Plugin class
- `plugin_api.h`: PluginAPI interface
- `types.h`: Data structures (Course, ScheduleEntry, etc.)
- `exceptions.h`: Exception classes

**Build:**
- `CMakeLists.txt`: CMake build configuration
- `cmake/`: CMake modules for find_package() support

**Note:** The C++ SDK is currently header-only, with implementation provided by ClassTop at runtime.

### Protocol Buffers (`proto/`)

- `classtop_plugin.proto`: Defines IPC protocol messages and services
  - Plugin registration
  - API calls
  - Event subscriptions
  - Lifecycle management

### Documentation (`docs/`)

**Python:**
- `QUICKSTART.md`: 5-minute quick start guide with examples

**C++:**
- `QUICKSTART.md`: C++ plugin development guide with examples

## Key Features by Component

### Python SDK
✅ Complete type hints for IDE support
✅ Pydantic models for data validation
✅ Async/await API design
✅ Event-driven architecture
✅ Hot reload with state persistence
✅ Comprehensive error handling

### C++ SDK
✅ Modern C++17 interface
✅ Header-only for easy integration
✅ Exception-based error handling
✅ Cross-platform (Windows/macOS/Linux)
✅ CMake build system
✅ Hot reload with state persistence

### Protocol Buffers
✅ Language-agnostic IPC protocol
✅ Strongly-typed messages
✅ Bidirectional event streaming
✅ Lifecycle management
✅ Shared memory support (C++)

## Build Artifacts

After building, you'll find:

**Python:**
- `python/dist/classtop_sdk-1.0.0.tar.gz` - Source distribution
- `python/dist/classtop_sdk-1.0.0-py3-none-any.whl` - Wheel package

**C++:**
- `cpp/build/lib/` - Compiled libraries (if any)
- `cpp/build/include/` - Installed headers

## Installation Paths

**Python SDK:**
```bash
pip install classtop-sdk
```

**C++ SDK:**
```bash
# System-wide installation
sudo make install  # Linux/macOS
cmake --install .  # Windows

# Default install locations:
# - Headers: /usr/local/include/classtop/
# - CMake: /usr/local/lib/cmake/ClassTopSDK/
```

## Usage in Projects

**Python:**
```python
from classtop_sdk import Plugin

class MyPlugin(Plugin):
    async def on_enable(self):
        courses = await self.api.get_courses()
```

**C++:**
```cpp
#include <classtop/classtop.h>

class MyPlugin : public classtop::Plugin {
    void OnEnable() override {
        auto courses = api_->GetCourses();
    }
};
```

## Next Steps

1. Read the quick start guides in `docs/`
2. Explore example plugins
3. Build your own plugin
4. Contribute improvements!

---

**Version:** 1.0.0
**Last Updated:** 2025-11-02
**Maintainer:** ClassTop Development Team
