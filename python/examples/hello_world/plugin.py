"""
Hello World Plugin Example
Demonstrates basic ClassTop plugin structure
"""

from classtop_sdk import Plugin


class HelloWorldPlugin(Plugin):
    """
    A simple Hello World plugin that demonstrates basic plugin functionality.
    """

    async def on_enable(self):
        """Called when plugin is enabled"""
        self.api.log_info("Hello World plugin enabled!")

        # Get current week
        week_info = await self.api.get_current_week()
        self.api.log_info(f"Current week: {week_info.week}")

        # Get all courses
        courses = await self.api.get_courses()
        self.api.log_info(f"Total courses: {len(courses)}")

        # List courses
        for course in courses:
            self.api.log_info(
                f"  📚 {course.name} - {course.teacher} @ {course.location}"
            )

        # Subscribe to events
        self.api.events.on("schedule_update", self.on_schedule_update)
        self.api.events.on("course_added", self.on_course_added)

        self.api.log_info("Hello World plugin initialized successfully!")

    async def on_disable(self):
        """Called when plugin is disabled"""
        # Unsubscribe from events
        self.api.events.off("schedule_update", self.on_schedule_update)
        self.api.events.off("course_added", self.on_course_added)

        self.api.log_info("Hello World plugin disabled. Goodbye!")

    async def on_schedule_update(self, data):
        """Handle schedule update events"""
        self.api.log_info(f"📅 Schedule updated: {data}")

    async def on_course_added(self, data):
        """Handle course added events"""
        self.api.log_info(f"➕ New course added: {data}")

    async def on_save(self):
        """Save plugin state for hot reload"""
        return {
            "enabled_count": 1,
            "message": "Hello World state saved",
        }

    async def on_restore(self, state):
        """Restore plugin state after hot reload"""
        self.api.log_info(f"Restored state: {state.get('message', 'No state')}")
