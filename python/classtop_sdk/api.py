"""
Plugin API interface for interacting with ClassTop
"""

from typing import List, Dict, Any, Optional
import logging
from .types import Course, ScheduleEntry, WeekInfo
from .events import EventBus
from .exceptions import PluginApiError, PermissionDeniedError

logger = logging.getLogger(__name__)


class PluginAPI:
    """
    API interface provided to plugins for interacting with ClassTop.

    This class provides methods for accessing courses, schedules, settings,
    events, and other ClassTop features.

    Example:
        ```python
        class MyPlugin(Plugin):
            async def on_enable(self):
                # Access courses
                courses = await self.api.get_courses()

                # Listen to events
                self.api.events.on("schedule_update", self.on_schedule_update)

                # Log messages
                self.api.log_info("Plugin enabled!")
        ```
    """

    def __init__(
        self,
        event_bus: EventBus,
        plugin_id: str,
        permissions: List[str],
    ):
        """
        Initialize PluginAPI.

        Args:
            event_bus: Event bus instance
            plugin_id: Plugin identifier
            permissions: List of granted permissions
        """
        self.events = event_bus
        self.plugin_id = plugin_id
        self._permissions = set(permissions)
        self._logger = logger

    # ========== Permission Management ==========

    def has_permission(self, permission: str) -> bool:
        """
        Check if plugin has a specific permission.

        Args:
            permission: Permission to check

        Returns:
            True if permission is granted
        """
        return permission in self._permissions

    def require_permission(self, permission: str) -> None:
        """
        Require a specific permission, raise exception if not granted.

        Args:
            permission: Required permission

        Raises:
            PermissionDeniedError: If permission is not granted
        """
        if not self.has_permission(permission):
            raise PermissionDeniedError(permission)

    # ========== Course API ==========

    async def get_courses(self) -> List[Course]:
        """
        Get all courses.

        Returns:
            List of Course objects

        Raises:
            PermissionDeniedError: If 'read:courses' permission is missing
            PluginApiError: If API call fails

        Example:
            ```python
            courses = await self.api.get_courses()
            for course in courses:
                print(f"{course.name} - {course.teacher}")
            ```
        """
        self.require_permission("read:courses")
        # Implementation will be provided by ClassTop
        raise NotImplementedError("This method is implemented by ClassTop")

    async def get_course(self, course_id: int) -> Optional[Course]:
        """
        Get a specific course by ID.

        Args:
            course_id: Course ID

        Returns:
            Course object or None if not found

        Raises:
            PermissionDeniedError: If 'read:courses' permission is missing
        """
        self.require_permission("read:courses")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def add_course(
        self,
        name: str,
        teacher: str = "",
        location: str = "",
        color: str = "#1976d2",
        note: str = "",
    ) -> int:
        """
        Add a new course.

        Args:
            name: Course name
            teacher: Teacher name
            location: Course location
            color: Color (hex format)
            note: Additional notes

        Returns:
            ID of the created course

        Raises:
            PermissionDeniedError: If 'modify:courses' permission is missing
            PluginApiError: If API call fails

        Example:
            ```python
            course_id = await self.api.add_course(
                name="Mathematics",
                teacher="Dr. Smith",
                location="Room 101"
            )
            ```
        """
        self.require_permission("modify:courses")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def update_course(
        self,
        course_id: int,
        name: Optional[str] = None,
        teacher: Optional[str] = None,
        location: Optional[str] = None,
        color: Optional[str] = None,
        note: Optional[str] = None,
    ) -> None:
        """
        Update an existing course.

        Args:
            course_id: Course ID to update
            name: New course name (optional)
            teacher: New teacher name (optional)
            location: New location (optional)
            color: New color (optional)
            note: New note (optional)

        Raises:
            PermissionDeniedError: If 'modify:courses' permission is missing
        """
        self.require_permission("modify:courses")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def delete_course(self, course_id: int) -> None:
        """
        Delete a course.

        Args:
            course_id: Course ID to delete

        Raises:
            PermissionDeniedError: If 'modify:courses' permission is missing
        """
        self.require_permission("modify:courses")
        raise NotImplementedError("This method is implemented by ClassTop")

    # ========== Schedule API ==========

    async def get_schedule_for_week(self, week: int) -> Dict[int, List[ScheduleEntry]]:
        """
        Get schedule for a specific week.

        Args:
            week: Week number

        Returns:
            Dictionary mapping day_of_week (1-7) to list of schedule entries

        Raises:
            PermissionDeniedError: If 'read:schedules' permission is missing

        Example:
            ```python
            schedule = await self.api.get_schedule_for_week(1)
            for day, entries in schedule.items():
                print(f"Day {day}: {len(entries)} classes")
            ```
        """
        self.require_permission("read:schedules")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def add_schedule_entry(
        self,
        course_id: int,
        day_of_week: int,
        start_time: str,
        end_time: str,
        weeks: List[int],
    ) -> int:
        """
        Add a schedule entry.

        Args:
            course_id: Course ID
            day_of_week: Day of week (1=Monday, 7=Sunday)
            start_time: Start time (HH:MM format)
            end_time: End time (HH:MM format)
            weeks: List of week numbers

        Returns:
            ID of created schedule entry

        Raises:
            PermissionDeniedError: If 'modify:schedules' permission is missing

        Example:
            ```python
            entry_id = await self.api.add_schedule_entry(
                course_id=1,
                day_of_week=1,
                start_time="08:00",
                end_time="09:40",
                weeks=[1, 2, 3, 4, 5]
            )
            ```
        """
        self.require_permission("modify:schedules")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def delete_schedule_entry(self, entry_id: int) -> None:
        """
        Delete a schedule entry.

        Args:
            entry_id: Schedule entry ID

        Raises:
            PermissionDeniedError: If 'modify:schedules' permission is missing
        """
        self.require_permission("modify:schedules")
        raise NotImplementedError("This method is implemented by ClassTop")

    # ========== Settings API ==========

    async def get_setting(self, key: str) -> Optional[str]:
        """
        Get a setting value.

        Args:
            key: Setting key

        Returns:
            Setting value or None if not found

        Raises:
            PermissionDeniedError: If 'access:settings' permission is missing
        """
        self.require_permission("access:settings")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def set_setting(self, key: str, value: str) -> None:
        """
        Set a setting value.

        Args:
            key: Setting key
            value: Setting value

        Raises:
            PermissionDeniedError: If 'access:settings' permission is missing
        """
        self.require_permission("access:settings")
        raise NotImplementedError("This method is implemented by ClassTop")

    async def get_current_week(self) -> WeekInfo:
        """
        Get current week information.

        Returns:
            WeekInfo object containing week number and calculation mode

        Example:
            ```python
            week_info = await self.api.get_current_week()
            print(f"Current week: {week_info.week}")
            ```
        """
        raise NotImplementedError("This method is implemented by ClassTop")

    # ========== Plugin Storage API ==========

    async def get_plugin_data(self, key: str) -> Optional[Any]:
        """
        Get plugin-specific data.

        Plugins have their own isolated storage namespace.

        Args:
            key: Data key

        Returns:
            Stored value or None

        Example:
            ```python
            # Store data
            await self.api.set_plugin_data("counter", 42)

            # Retrieve data
            counter = await self.api.get_plugin_data("counter")
            ```
        """
        raise NotImplementedError("This method is implemented by ClassTop")

    async def set_plugin_data(self, key: str, value: Any) -> None:
        """
        Set plugin-specific data.

        Args:
            key: Data key
            value: Value to store (must be JSON-serializable)
        """
        raise NotImplementedError("This method is implemented by ClassTop")

    async def delete_plugin_data(self, key: str) -> None:
        """
        Delete plugin-specific data.

        Args:
            key: Data key to delete
        """
        raise NotImplementedError("This method is implemented by ClassTop")

    # ========== Logging API ==========

    def log_info(self, message: str) -> None:
        """
        Log an info message.

        Args:
            message: Log message

        Example:
            ```python
            self.api.log_info("Plugin initialized successfully")
            ```
        """
        self._logger.info(f"[Plugin:{self.plugin_id}] {message}")

    def log_warning(self, message: str) -> None:
        """
        Log a warning message.

        Args:
            message: Log message
        """
        self._logger.warning(f"[Plugin:{self.plugin_id}] {message}")

    def log_error(self, message: str) -> None:
        """
        Log an error message.

        Args:
            message: Log message
        """
        self._logger.error(f"[Plugin:{self.plugin_id}] {message}")

    def log_debug(self, message: str) -> None:
        """
        Log a debug message.

        Args:
            message: Log message
        """
        self._logger.debug(f"[Plugin:{self.plugin_id}] {message}")
