# Hello World Plugin

A simple ClassTop plugin that demonstrates basic plugin functionality.

## Features

- Lists all courses on startup
- Shows current week information
- Listens to schedule and course events
- Demonstrates hot reload state saving/restoration

## Installation

1. Copy this directory to your ClassTop plugins folder:
   - Windows: `%APPDATA%\ClassTop\plugins\`
   - macOS/Linux: `~/.classtop/plugins/`

2. Install dependencies:
   ```bash
   pip install classtop-sdk
   ```

3. Enable the plugin in ClassTop:
   - Settings → Plugin Management → Hello World → Enable

## Usage

Once enabled, the plugin will:
- Log all courses with their teachers and locations
- Display the current week number
- React to schedule updates
- React to new courses being added

Check ClassTop logs to see the plugin output.

## Learning Points

This example demonstrates:

1. **Plugin Lifecycle**
   - `on_enable()` - Initialize plugin
   - `on_disable()` - Clean up resources

2. **API Usage**
   - `get_current_week()` - Get week information
   - `get_courses()` - Fetch courses

3. **Event System**
   - `events.on()` - Subscribe to events
   - `events.off()` - Unsubscribe from events

4. **Hot Reload**
   - `on_save()` - Save state
   - `on_restore()` - Restore state

5. **Logging**
   - `log_info()` - Log messages

## Next Steps

- Check out the [Course Statistics Example](../course_statistics/) for advanced features
- Read the [Python SDK Guide](../../docs/python/QUICKSTART.md)
