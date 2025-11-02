"""
ClassTop Plugin SDK for Python

Official SDK for developing ClassTop plugins in Python.
"""

__version__ = "1.0.0"
__author__ = "ClassTop Development Team"
__license__ = "MPL-2.0"

from .plugin import Plugin
from .api import PluginAPI
from .types import (
    Course,
    ScheduleEntry,
    PluginConfig,
    PluginMetadata,
)
from .exceptions import (
    PluginError,
    PluginLoadError,
    PluginApiError,
    PermissionDeniedError,
    PluginTimeoutError,
)
from .events import EventBus, EventHandler

__all__ = [
    # Core
    "Plugin",
    "PluginAPI",
    # Types
    "Course",
    "ScheduleEntry",
    "PluginConfig",
    "PluginMetadata",
    # Exceptions
    "PluginError",
    "PluginLoadError",
    "PluginApiError",
    "PermissionDeniedError",
    "PluginTimeoutError",
    # Events
    "EventBus",
    "EventHandler",
]
