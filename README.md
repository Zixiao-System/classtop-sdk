# ClassTop Plugin SDK

Official Software Development Kit for creating ClassTop plugins in Python and C++.

## Features

- **Multi-language Support**: Create plugins in Python or C++
- **Type-safe APIs**: Full type definitions and interfaces
- **Easy Integration**: Simple API for accessing ClassTop features
- **Hot Reload**: Support for plugin hot reloading
- **Event System**: React to schedule changes and application events
- **Cross-platform**: Works on Windows, macOS, and Linux

## Quick Start

### Python Plugin

```python
from classtop_sdk import Plugin

class MyPlugin(Plugin):
    async def on_enable(self):
        self.api.log_info("Plugin enabled!")
        courses = await self.api.get_courses()
        print(f"Found {len(courses)} courses")

    async def on_disable(self):
        self.api.log_info("Plugin disabled!")
```

### C++ Plugin

```cpp
#include <classtop/plugin.h>

class MyPlugin : public classtop::Plugin {
public:
    void OnEnable() override {
        api_->LogInfo("Plugin enabled!");
        auto courses = api_->GetCourses();
    }

    void OnDisable() override {
        api_->LogInfo("Plugin disabled!");
    }
};

CLASSTOP_PLUGIN_EXPORT(MyPlugin)
```

## Installation

### Python SDK

```bash
pip install classtop-sdk
```

### C++ SDK

**CMake**:
```cmake
find_package(ClassTopSDK REQUIRED)
target_link_libraries(my_plugin ClassTopSDK::ClassTopSDK)
```

**Manual**:
```bash
git clone https://github.com/Zixiao-System/Classtop-SDK.git
cd Classtop-SDK/cpp
mkdir build && cd build
cmake ..
make install
```

## Directory Structure

```
Classtop-SDK/
├── python/                 # Python SDK
│   ├── classtop_sdk/      # Main package
│   ├── setup.py           # Installation script
│   └── examples/          # Python examples
├── cpp/                   # C++ SDK
│   ├── include/           # Header files
│   ├── src/               # Implementation
│   ├── examples/          # C++ examples
│   └── CMakeLists.txt     # Build configuration
├── proto/                 # Protocol Buffers definitions
├── docs/                  # Documentation
└── tools/                 # Development tools
```

## Documentation

- [Python SDK Guide](docs/python/GUIDE.md)
- [C++ SDK Guide](docs/cpp/GUIDE.md)
- [API Reference](docs/API_REFERENCE.md)
- [Plugin Development Tutorial](docs/TUTORIAL.md)

## Examples

See the `examples/` directory for complete plugin examples:

**Python**:
- `hello_world` - Basic plugin structure
- `course_statistics` - Data analysis with UI
- `schedule_export` - Export schedules to multiple formats

**C++**:
- `hello_world` - Basic C++ plugin
- `performance_monitor` - Multi-threading example
- `image_processor` - Shared memory example

## Requirements

### Python SDK
- Python 3.10+
- pydantic >= 2.0
- grpcio >= 1.50

### C++ SDK
- C++17 or later
- CMake 3.15+
- gRPC 1.50+
- Protocol Buffers 3.20+

## License

Mozilla Public License 2.0

## Contributing

Contributions are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Support

- Documentation: https://docs.classtop.example.com
- Issues: https://github.com/Zixiao-System/Classtop-SDK/issues
- Discussion: https://github.com/Zixiao-System/classtop/discussions

## Related Projects

- [ClassTop](https://github.com/Zixiao-System/classtop) - Main application
- [ClassTop Management Server](https://github.com/Zixiao-System/Classtop-Management-Server) - Enterprise management server
