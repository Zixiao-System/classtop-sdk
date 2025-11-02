# ClassTop Python SDK Quick Start Guide

This guide will help you create your first ClassTop plugin using the Python SDK.

## Installation

Install the SDK using pip:

```bash
pip install classtop-sdk
```

## Creating Your First Plugin

### 1. Create Plugin Directory

```bash
mkdir my_first_plugin
cd my_first_plugin
```

### 2. Create `plugin.yaml`

```yaml
metadata:
  id: "com.example.myfirstplugin"
  name: "My First Plugin"
  version: "1.0.0"
  author: "your-email@example.com"
  description: "My first ClassTop plugin"
  language: "python"

dependencies:
  classtop_version: ">=2.0.0"
  python_packages:
    - classtop-sdk>=1.0.0

permissions:
  - read:courses
  - read:schedules
  - emit:events
```

### 3. Create `plugin.py`

```python
from classtop_sdk import Plugin

class MyFirstPlugin(Plugin):
    """My first ClassTop plugin"""

    async def on_enable(self):
        """Called when plugin is enabled"""
        self.api.log_info("Hello from my first plugin!")

        # Get all courses
        courses = await self.api.get_courses()
        self.api.log_info(f"Found {len(courses)} courses")

        # List courses
        for course in courses:
            self.api.log_info(f"  - {course.name} ({course.teacher})")

        # Listen to schedule updates
        self.api.events.on("schedule_update", self.on_schedule_update)

    async def on_disable(self):
        """Called when plugin is disabled"""
        self.api.log_info("Goodbye from my first plugin!")

        # Clean up event listeners
        self.api.events.off("schedule_update", self.on_schedule_update)

    async def on_schedule_update(self, data):
        """Handle schedule update events"""
        self.api.log_info(f"Schedule updated: {data}")
```

### 4. Install Plugin

Copy your plugin directory to ClassTop's plugin folder:

**Windows:**
```powershell
Copy-Item -Recurse my_first_plugin "$env:APPDATA\ClassTop\plugins\"
```

**macOS/Linux:**
```bash
cp -r my_first_plugin ~/.classtop/plugins/
```

### 5. Enable Plugin

1. Open ClassTop
2. Go to **Settings → Plugin Management**
3. Find "My First Plugin" in the list
4. Click **Enable**

## API Examples

### Working with Courses

```python
# Get all courses
courses = await self.api.get_courses()

# Get specific course
course = await self.api.get_course(course_id=1)

# Add a new course
course_id = await self.api.add_course(
    name="Mathematics",
    teacher="Dr. Smith",
    location="Room 101",
    color="#1976d2",
    note="Bring calculator"
)

# Update course
await self.api.update_course(
    course_id=1,
    teacher="Dr. Johnson"
)

# Delete course
await self.api.delete_course(course_id=1)
```

### Working with Schedules

```python
# Get schedule for week 1
schedule = await self.api.get_schedule_for_week(week=1)

for day, entries in schedule.items():
    print(f"Day {day}: {len(entries)} classes")
    for entry in entries:
        print(f"  {entry.start_time} - {entry.end_time}")

# Add schedule entry
entry_id = await self.api.add_schedule_entry(
    course_id=1,
    day_of_week=1,  # Monday
    start_time="08:00",
    end_time="09:40",
    weeks=[1, 2, 3, 4, 5]
)

# Delete schedule entry
await self.api.delete_schedule_entry(entry_id=1)
```

### Event Handling

```python
class MyPlugin(Plugin):
    async def on_enable(self):
        # Listen to events
        self.api.events.on("schedule_update", self.on_schedule_update)
        self.api.events.on("course_added", self.on_course_added)

        # One-time event listener
        self.api.events.once("init_complete", self.on_init_complete)

    async def on_schedule_update(self, data):
        print(f"Schedule updated: {data}")

    async def on_course_added(self, data):
        print(f"New course added: {data}")

    async def on_init_complete(self):
        print("Initialization complete!")

    async def on_disable(self):
        # Clean up listeners
        self.api.events.off("schedule_update", self.on_schedule_update)
        self.api.events.off("course_added", self.on_course_added)
```

### Plugin Storage

```python
# Save data
await self.api.set_plugin_data("counter", 42)
await self.api.set_plugin_data("settings", {"theme": "dark"})

# Load data
counter = await self.api.get_plugin_data("counter")
settings = await self.api.get_plugin_data("settings")

# Delete data
await self.api.delete_plugin_data("counter")
```

### Hot Reload Support

```python
class MyPlugin(Plugin):
    def __init__(self, api):
        super().__init__(api)
        self.counter = 0

    async def on_save(self):
        """Save state before reload"""
        return {
            "counter": self.counter,
            "timestamp": time.time()
        }

    async def on_restore(self, state):
        """Restore state after reload"""
        self.counter = state.get("counter", 0)
        self.api.log_info(f"Restored counter: {self.counter}")
```

## Error Handling

```python
from classtop_sdk import (
    PermissionDeniedError,
    PluginApiError,
    PluginNotFoundError
)

class MyPlugin(Plugin):
    async def on_enable(self):
        try:
            courses = await self.api.get_courses()
        except PermissionDeniedError as e:
            self.api.log_error(f"Permission denied: {e.permission}")
        except PluginApiError as e:
            self.api.log_error(f"API error: {e.message}")
        except Exception as e:
            self.api.log_error(f"Unexpected error: {e}")
```

## Best Practices

1. **Always clean up in `on_disable()`**
   - Unregister event listeners
   - Close file handles
   - Cancel background tasks

2. **Use async/await properly**
   - All API calls are async
   - Use `await` when calling API methods

3. **Handle permissions**
   - Declare required permissions in `plugin.yaml`
   - Handle `PermissionDeniedError` gracefully

4. **Log appropriately**
   - Use `log_info()` for normal messages
   - Use `log_error()` for errors
   - Use `log_debug()` for debugging

5. **Test hot reload**
   - Implement `on_save()` and `on_restore()`
   - Test your plugin can reload without losing state

## Next Steps

- Read the [Full API Reference](API_REFERENCE.md)
- Check out [Example Plugins](../examples/python/)
- Learn about [Advanced Features](ADVANCED.md)
- Join the [Community Discussion](https://github.com/Zixiao-System/classtop/discussions)
