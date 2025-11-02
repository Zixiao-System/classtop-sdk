# ClassTop Plugin SDK - Quick Reference

## Installation

### Python SDK
```bash
pip install classtop-sdk
```

### C++ SDK
```bash
cd cpp
mkdir build && cd build
cmake ..
sudo make install
```

## Create Your First Plugin (5 minutes)

### Python

**1. Create `plugin.yaml`:**
```yaml
metadata:
  id: "com.example.myplugin"
  name: "My Plugin"
  version: "1.0.0"
  author: "you@example.com"
  language: "python"

permissions:
  - read:courses
```

**2. Create `plugin.py`:**
```python
from classtop_sdk import Plugin

class MyPlugin(Plugin):
    async def on_enable(self):
        self.api.log_info("Plugin enabled!")
        courses = await self.api.get_courses()
        for course in courses:
            self.api.log_info(f"📚 {course.name}")

    async def on_disable(self):
        self.api.log_info("Plugin disabled!")
```

**3. Install:**
- Copy to: `~/.classtop/plugins/my_plugin/` (Linux/macOS)
- Or: `%APPDATA%\ClassTop\plugins\my_plugin\` (Windows)

### C++

**1. Create `plugin.yaml`:**
```yaml
metadata:
  id: "com.example.mycppplugin"
  name: "My C++ Plugin"
  version: "1.0.0"
  author: "you@example.com"
  language: "cpp"

permissions:
  - read:courses
```

**2. Create `plugin.cpp`:**
```cpp
#include <classtop/classtop.h>

class MyPlugin : public classtop::Plugin {
public:
    MyPlugin(std::shared_ptr<classtop::PluginAPI> api) : Plugin(api) {}

    void OnEnable() override {
        api_->LogInfo("Plugin enabled!");
        auto courses = api_->GetCourses();
        for (const auto& course : courses) {
            api_->LogInfo("📚 " + course.name);
        }
    }

    void OnDisable() override {
        api_->LogInfo("Plugin disabled!");
    }

    std::string GetId() const override {
        return "com.example.mycppplugin";
    }
};

CLASSTOP_PLUGIN_EXPORT(MyPlugin)
```

**3. Create `CMakeLists.txt`:**
```cmake
cmake_minimum_required(VERSION 3.15)
project(MyPlugin)
set(CMAKE_CXX_STANDARD 17)

find_package(ClassTopSDK REQUIRED)

add_library(myplugin SHARED plugin.cpp)
target_link_libraries(myplugin ClassTopSDK::ClassTopSDK)
```

**4. Build:**
```bash
mkdir build && cd build
cmake ..
make
```

## API Quick Reference

### Courses
```python
# Python
courses = await api.get_courses()
course_id = await api.add_course("Math", "Dr. Smith", "Room 101")
await api.update_course(course_id, teacher="Dr. Johnson")
await api.delete_course(course_id)
```

```cpp
// C++
auto courses = api_->GetCourses();
int id = api_->AddCourse("Math", "Dr. Smith", "Room 101");
api_->UpdateCourse(id, {{"teacher", "Dr. Johnson"}});
api_->DeleteCourse(id);
```

### Schedules
```python
# Python
schedule = await api.get_schedule_for_week(1)
entry_id = await api.add_schedule_entry(
    course_id=1, day_of_week=1,
    start_time="08:00", end_time="09:40",
    weeks=[1,2,3,4,5]
)
```

```cpp
// C++
auto schedule = api_->GetScheduleForWeek(1);
int id = api_->AddScheduleEntry(
    1, 1, "08:00", "09:40", {1,2,3,4,5}
);
```

### Events
```python
# Python
api.events.on("schedule_update", my_handler)
await api.events.emit("custom_event", {"data": "value"})
```

```cpp
// C++
api_->On("schedule_update", [](const std::string& data) {
    // Handle event
});
api_->EmitEvent("custom_event", R"({"data": "value"})");
```

### Storage
```python
# Python
await api.set_plugin_data("key", "value")
value = await api.get_plugin_data("key")
```

```cpp
// C++
api_->SetPluginData("key", "value");
std::string value = api_->GetPluginData("key");
```

## Documentation

- [Python Quick Start](docs/python/QUICKSTART.md)
- [C++ Quick Start](docs/cpp/QUICKSTART.md)
- [Project Structure](STRUCTURE.md)
- [Contributing](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)

## Examples

- Python: `python/examples/hello_world/`
- C++: `cpp/examples/` (coming soon)

## Support

- Issues: https://github.com/Zixiao-System/Classtop-SDK/issues
- Discussions: https://github.com/Zixiao-System/classtop/discussions
- Main Project: https://github.com/Zixiao-System/classtop

## License

MPL-2.0 - See [LICENSE](LICENSE)
