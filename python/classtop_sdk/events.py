"""
Event system for ClassTop plugins
"""

from typing import Callable, Dict, List, Any, Optional
from collections import defaultdict
import asyncio
import logging

logger = logging.getLogger(__name__)


class EventHandler:
    """Event handler callback wrapper"""

    def __init__(self, callback: Callable, once: bool = False):
        self.callback = callback
        self.once = once

    async def __call__(self, *args, **kwargs):
        if asyncio.iscoroutinefunction(self.callback):
            return await self.callback(*args, **kwargs)
        else:
            return self.callback(*args, **kwargs)


class EventBus:
    """
    Event bus for plugin event handling.

    Provides pub/sub event system for plugins to communicate with
    ClassTop and other plugins.

    Example:
        ```python
        # Listen to events
        def on_schedule_update(data):
            print(f"Schedule updated: {data}")

        event_bus.on("schedule_update", on_schedule_update)

        # Emit events
        await event_bus.emit("schedule_update", {"course_id": 123})

        # Remove listener
        event_bus.off("schedule_update", on_schedule_update)
        ```
    """

    def __init__(self):
        self._listeners: Dict[str, List[EventHandler]] = defaultdict(list)
        self._wildcard_listeners: List[EventHandler] = []

    def on(self, event_name: str, callback: Callable) -> None:
        """
        Register an event listener.

        Args:
            event_name: Name of the event to listen to
            callback: Callback function (can be sync or async)

        Example:
            ```python
            def my_handler(data):
                print(f"Received: {data}")

            event_bus.on("my_event", my_handler)
            ```
        """
        handler = EventHandler(callback, once=False)
        self._listeners[event_name].append(handler)
        logger.debug(f"Registered listener for event: {event_name}")

    def once(self, event_name: str, callback: Callable) -> None:
        """
        Register a one-time event listener.

        The listener will be automatically removed after being called once.

        Args:
            event_name: Name of the event to listen to
            callback: Callback function (can be sync or async)

        Example:
            ```python
            event_bus.once("init_complete", lambda: print("Initialized!"))
            ```
        """
        handler = EventHandler(callback, once=True)
        self._listeners[event_name].append(handler)
        logger.debug(f"Registered one-time listener for event: {event_name}")

    def off(self, event_name: str, callback: Optional[Callable] = None) -> None:
        """
        Remove an event listener.

        Args:
            event_name: Name of the event
            callback: Callback function to remove (if None, removes all listeners for this event)

        Example:
            ```python
            # Remove specific listener
            event_bus.off("my_event", my_handler)

            # Remove all listeners for event
            event_bus.off("my_event")
            ```
        """
        if callback is None:
            # Remove all listeners for this event
            self._listeners[event_name].clear()
            logger.debug(f"Removed all listeners for event: {event_name}")
        else:
            # Remove specific listener
            self._listeners[event_name] = [
                h for h in self._listeners[event_name] if h.callback != callback
            ]
            logger.debug(f"Removed listener for event: {event_name}")

    async def emit(self, event_name: str, data: Any = None) -> None:
        """
        Emit an event to all registered listeners.

        Args:
            event_name: Name of the event to emit
            data: Event data payload

        Example:
            ```python
            await event_bus.emit("schedule_update", {
                "course_id": 123,
                "action": "added"
            })
            ```
        """
        logger.debug(f"Emitting event: {event_name}")

        # Call event-specific listeners
        handlers_to_remove = []
        for handler in self._listeners[event_name]:
            try:
                await handler(data)
            except Exception as e:
                logger.error(f"Error in event handler for '{event_name}': {e}")

            if handler.once:
                handlers_to_remove.append(handler)

        # Remove one-time listeners
        for handler in handlers_to_remove:
            self._listeners[event_name].remove(handler)

        # Call wildcard listeners
        for handler in self._wildcard_listeners:
            try:
                await handler(event_name, data)
            except Exception as e:
                logger.error(f"Error in wildcard event handler: {e}")

    def on_any(self, callback: Callable) -> None:
        """
        Register a wildcard listener that receives all events.

        Args:
            callback: Callback function that receives (event_name, data)

        Example:
            ```python
            def log_all_events(event_name, data):
                print(f"Event: {event_name}, Data: {data}")

            event_bus.on_any(log_all_events)
            ```
        """
        handler = EventHandler(callback, once=False)
        self._wildcard_listeners.append(handler)
        logger.debug("Registered wildcard event listener")

    def remove_all_listeners(self) -> None:
        """Remove all event listeners."""
        self._listeners.clear()
        self._wildcard_listeners.clear()
        logger.debug("Removed all event listeners")

    def get_listener_count(self, event_name: Optional[str] = None) -> int:
        """
        Get the number of listeners.

        Args:
            event_name: Specific event name, or None for total count

        Returns:
            Number of listeners
        """
        if event_name is not None:
            return len(self._listeners[event_name])
        else:
            return sum(len(handlers) for handlers in self._listeners.values())
