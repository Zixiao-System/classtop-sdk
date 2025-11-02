"""
Base plugin class for ClassTop plugins
"""

from typing import Dict, Any, Optional
from abc import ABC, abstractmethod
from .api import PluginAPI


class Plugin(ABC):
    """
    Base class for all ClassTop plugins.

    Plugins must inherit from this class and implement the required lifecycle methods.

    Example:
        ```python
        from classtop_sdk import Plugin

        class MyPlugin(Plugin):
            async def on_enable(self):
                self.api.log_info("Plugin enabled!")

            async def on_disable(self):
                self.api.log_info("Plugin disabled!")
        ```
    """

    def __init__(self, api: PluginAPI):
        """
        Initialize the plugin.

        Args:
            api: The PluginAPI instance for interacting with ClassTop
        """
        self.api = api
        self._config: Dict[str, Any] = {}
        self._state: Dict[str, Any] = {}

    @property
    def id(self) -> str:
        """
        Get the plugin ID.

        Returns:
            Plugin identifier (class name by default)
        """
        return self.__class__.__name__

    @property
    def config(self) -> Dict[str, Any]:
        """Get plugin configuration"""
        return self._config

    @config.setter
    def config(self, value: Dict[str, Any]):
        """Set plugin configuration"""
        self._config = value

    @property
    def state(self) -> Dict[str, Any]:
        """Get plugin state"""
        return self._state

    @abstractmethod
    async def on_enable(self) -> None:
        """
        Called when the plugin is enabled.

        This is where you should initialize your plugin, register event listeners,
        and set up any resources.

        Raises:
            PluginError: If plugin initialization fails
        """
        pass

    @abstractmethod
    async def on_disable(self) -> None:
        """
        Called when the plugin is disabled.

        This is where you should clean up resources, unregister event listeners,
        and save any necessary state.

        Raises:
            PluginError: If plugin cleanup fails
        """
        pass

    async def on_save(self) -> Dict[str, Any]:
        """
        Save plugin state for hot reload.

        Override this method to save custom state that should persist
        across plugin reloads.

        Returns:
            Dictionary containing plugin state

        Example:
            ```python
            async def on_save(self) -> Dict[str, Any]:
                return {
                    "counter": self.counter,
                    "cached_data": self.cache,
                }
            ```
        """
        return self._state

    async def on_restore(self, state: Dict[str, Any]) -> None:
        """
        Restore plugin state after hot reload.

        Override this method to restore custom state after a plugin reload.

        Args:
            state: Previously saved state dictionary

        Example:
            ```python
            async def on_restore(self, state: Dict[str, Any]) -> None:
                self.counter = state.get("counter", 0)
                self.cache = state.get("cached_data", {})
            ```
        """
        self._state = state

    async def on_config_change(self, key: str, value: Any) -> None:
        """
        Called when plugin configuration changes.

        Override this method to react to configuration changes.

        Args:
            key: Configuration key that changed
            value: New configuration value

        Example:
            ```python
            async def on_config_change(self, key: str, value: Any) -> None:
                if key == "refresh_interval":
                    self.update_timer(value)
            ```
        """
        pass
