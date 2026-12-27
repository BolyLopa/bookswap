# === Stage 83: Система плагинов ===
# Project: BookSwap
from __future__ import annotations
from typing import Callable, Dict, TypeVar, Any

Extension = TypeVar("Extension", bound=Callable[..., Any])


class BookSwapPluginRegistry:
    """A simple plugin registry for BookSwap extensions."""

    def __init__(self) -> None:
        self._plugins: Dict[str, Callable[..., Any]] = {}

    def register(self, name: str, plugin: Extension) -> None:
        """Register a plugin function under a name."""
        self._plugins[name] = plugin

    def has(self, name: str) -> bool:
        """Check whether a plugin with the given name is registered."""
        return name in self._plugins

    def register_all(self, plugins: Dict[str, Extension]) -> None:
        """Register a mapping of plugin names to plugin functions."""
        for name, plugin in plugins.items():
            self.register(name, plugin)

    def get(self, name: str) -> Callable[..., Any]:
        """Return the plugin function for the given name."""
        return self._plugins[name]

    def call(self, name: str, *args: Any, **kwargs: Any) -> Any:
        """Retrieve and invoke a plugin with the given arguments."""
        plugin = self._plugins[name]
        return plugin(*args, **kwargs)

    def call_all(self, event: str, *args: Any, **kwargs: Any) -> list:
        """Invoke every plugin registered for the given event."""
        results = []
        for plugin in self._plugins.values():
            wrapped = _make_event_handler(plugin, event)
            results.append(wrapped(*args, **kwargs))
        return results

    def unregister(self, name: str) -> None:
        """Remove a plugin from the registry."""
        self._plugins.pop(name, None)

    def names(self) -> list:
        """Return the sorted list of registered plugin names."""
        return sorted(self._plugins)


def _make_event_handler(plugin: Callable[..., Any], event: str) -> Callable[..., Any]:
    """Wrap a plain plugin so it can be attached to an event name."""
    def handler(*args: Any, **kwargs: Any) -> Any:
        return plugin(event, *args, **kwargs)

    return handler


class Plugin:
    """A lightweight plugin definition with a name and function."""

    def __init__(self, name: str, func: Callable[..., Any]) -> None:
        self.name = name
        self.func = func


def build_demo_registry() -> BookSwapPluginRegistry:
    """Construct a registry with a couple of example extensions."""
    registry = BookSwapPluginRegistry()

    def notify_exchanges(*args: Any, **kwargs: Any) -> str:
        return "exchange-notified"

    def log_activity(*args: Any, **kwargs: Any) -> str:
        return "activity-logged"

    registry.register_all(
        {
            "notify": notify_exchanges,
            "log": log_activity,
        }
    )
    return registry
