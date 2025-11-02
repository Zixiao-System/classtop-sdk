# ClassTop C++ SDK Quick Start Guide

This guide will help you create your first ClassTop plugin using the C++ SDK.

## Installation

### Using CMake

Add ClassTop SDK to your project:

```cmake
find_package(ClassTopSDK REQUIRED)
target_link_libraries(my_plugin ClassTopSDK::ClassTopSDK)
```

### Manual Installation

```bash
git clone https://github.com/Zixiao-System/Classtop-SDK.git
cd Classtop-SDK/cpp
mkdir build && cd build
cmake ..
make install
```

## Creating Your First Plugin

### 1. Create Plugin Directory

```bash
mkdir my_first_cpp_plugin
cd my_first_cpp_plugin
```

### 2. Create `plugin.yaml`

```yaml
metadata:
  id: "com.example.myfirstcppplugin"
  name: "My First C++ Plugin"
  version: "1.0.0"
  author: "your-email@example.com"
  description: "My first ClassTop C++ plugin"
  language: "cpp"

dependencies:
  classtop_version: ">=2.0.0"

permissions:
  - read:courses
  - read:schedules
  - emit:events

ipc:
  protocol: "grpc"
  address: "localhost:50052"
```

### 3. Create `plugin.cpp`

```cpp
#include <classtop/classtop.h>
#include <iostream>

class MyFirstPlugin : public classtop::Plugin {
public:
    MyFirstPlugin(std::shared_ptr<classtop::PluginAPI> api)
        : classtop::Plugin(api) {}

    void OnEnable() override {
        api_->LogInfo("Hello from my first C++ plugin!");

        // Get all courses
        auto courses = api_->GetCourses();
        api_->LogInfo("Found " + std::to_string(courses.size()) + " courses");

        // List courses
        for (const auto& course : courses) {
            api_->LogInfo("  - " + course.name + " (" + course.teacher + ")");
        }

        // Listen to schedule updates
        api_->On("schedule_update", [this](const std::string& data) {
            OnScheduleUpdate(data);
        });
    }

    void OnDisable() override {
        api_->LogInfo("Goodbye from my first C++ plugin!");
    }

    std::string GetId() const override {
        return "com.example.myfirstcppplugin";
    }

private:
    void OnScheduleUpdate(const std::string& data) {
        api_->LogInfo("Schedule updated: " + data);
    }
};

// Export plugin
CLASSTOP_PLUGIN_EXPORT(MyFirstPlugin)
```

### 4. Create `CMakeLists.txt`

```cmake
cmake_minimum_required(VERSION 3.15)
project(MyFirstCppPlugin)

set(CMAKE_CXX_STANDARD 17)

# Find ClassTop SDK
find_package(ClassTopSDK REQUIRED)

# Create plugin library
add_library(myfirstcppplugin SHARED plugin.cpp)

target_link_libraries(myfirstcppplugin
    PRIVATE
        ClassTopSDK::ClassTopSDK
)

# Set output name
set_target_properties(myfirstcppplugin PROPERTIES
    PREFIX ""
    OUTPUT_NAME "plugin"
)

# Install
install(TARGETS myfirstcppplugin
    LIBRARY DESTINATION .
    RUNTIME DESTINATION .
)
```

### 5. Build Plugin

```bash
mkdir build && cd build
cmake ..
make
```

### 6. Install Plugin

Copy the built plugin to ClassTop's plugin folder:

**Windows:**
```powershell
Copy-Item -Recurse ..\* "$env:APPDATA\ClassTop\plugins\my_first_cpp_plugin\"
```

**macOS/Linux:**
```bash
cp -r ../* ~/.classtop/plugins/my_first_cpp_plugin/
```

## API Examples

### Working with Courses

```cpp
// Get all courses
auto courses = api_->GetCourses();

// Get specific course
try {
    auto course = api_->GetCourse(1);
    std::cout << course.name << std::endl;
} catch (const classtop::PluginNotFoundError& e) {
    api_->LogError("Course not found");
}

// Add a new course
int course_id = api_->AddCourse(
    "Mathematics",      // name
    "Dr. Smith",        // teacher
    "Room 101",         // location
    "#1976d2",          // color
    "Bring calculator"  // note
);

// Update course
std::map<std::string, std::string> updates;
updates["teacher"] = "Dr. Johnson";
api_->UpdateCourse(1, updates);

// Delete course
api_->DeleteCourse(1);
```

### Working with Schedules

```cpp
// Get schedule for week 1
auto schedule = api_->GetScheduleForWeek(1);

for (const auto& [day, entries] : schedule) {
    std::cout << "Day " << day << ": " << entries.size() << " classes" << std::endl;
    for (const auto& entry : entries) {
        std::cout << "  " << entry.start_time << " - " << entry.end_time << std::endl;
    }
}

// Add schedule entry
std::vector<int> weeks = {1, 2, 3, 4, 5};
int entry_id = api_->AddScheduleEntry(
    1,              // course_id
    1,              // day_of_week (Monday)
    "08:00",        // start_time
    "09:40",        // end_time
    weeks           // weeks
);

// Delete schedule entry
api_->DeleteScheduleEntry(1);
```

### Event Handling

```cpp
class MyPlugin : public classtop::Plugin {
public:
    void OnEnable() override {
        // Lambda event handler
        api_->On("schedule_update", [this](const std::string& data) {
            api_->LogInfo("Schedule updated: " + data);
        });

        // Member function event handler
        api_->On("course_added", [this](const std::string& data) {
            OnCourseAdded(data);
        });
    }

private:
    void OnCourseAdded(const std::string& data) {
        // Parse JSON data
        // ... process course addition
    }
};
```

### Plugin Storage

```cpp
// Save data
api_->SetPluginData("counter", "42");
api_->SetPluginData("settings", R"({"theme": "dark"})");

// Load data
std::string counter = api_->GetPluginData("counter");
std::string settings = api_->GetPluginData("settings");

// Delete data
api_->DeletePluginData("counter");
```

### Hot Reload Support

```cpp
class MyPlugin : public classtop::Plugin {
private:
    int counter_ = 0;

public:
    std::string OnSave() override {
        // Create JSON state
        return R"({
            "counter": )" + std::to_string(counter_) + R"(,
            "timestamp": )" + std::to_string(time(nullptr)) + R"(
        })";
    }

    void OnRestore(const std::string& state) override {
        // Parse JSON and restore state
        // counter_ = ...
        api_->LogInfo("Restored counter: " + std::to_string(counter_));
    }
};
```

## Error Handling

```cpp
#include <classtop/exceptions.h>

void MyPlugin::OnEnable() {
    try {
        auto courses = api_->GetCourses();
    } catch (const classtop::PermissionDeniedError& e) {
        api_->LogError("Permission denied: " + e.permission());
    } catch (const classtop::PluginApiError& e) {
        api_->LogError("API error: " + std::string(e.what()));
    } catch (const std::exception& e) {
        api_->LogError("Unexpected error: " + std::string(e.what()));
    }
}
```

## Multi-threading

```cpp
#include <thread>
#include <future>

class MyPlugin : public classtop::Plugin {
private:
    std::thread worker_thread_;

public:
    void OnEnable() override {
        // Launch background thread
        worker_thread_ = std::thread([this]() {
            BackgroundTask();
        });
    }

    void OnDisable() override {
        // Wait for thread to finish
        if (worker_thread_.joinable()) {
            worker_thread_.join();
        }
    }

private:
    void BackgroundTask() {
        while (/* running */) {
            // Process data...
            std::this_thread::sleep_for(std::chrono::seconds(1));
        }
    }
};
```

## Best Practices

1. **Memory Management**
   - Use smart pointers (`std::shared_ptr`, `std::unique_ptr`)
   - Clean up resources in `OnDisable()`

2. **Exception Safety**
   - Catch exceptions in event handlers
   - Use RAII for resource management

3. **Thread Safety**
   - Use mutexes for shared data
   - Be careful with callbacks from different threads

4. **Performance**
   - Avoid blocking operations in `OnEnable()`
   - Use background threads for heavy work

5. **Cross-platform**
   - Test on Windows, macOS, and Linux
   - Use CMake for build portability

## Next Steps

- Read the [Full API Reference](API_REFERENCE.md)
- Check out [Example Plugins](../examples/cpp/)
- Learn about [Shared Memory](SHARED_MEMORY.md)
- Join the [Community Discussion](https://github.com/Zixiao-System/classtop/discussions)
