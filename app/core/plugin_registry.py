
from app.core.plugin_manager import PluginManager


def create_plugin_manager():
    manager = PluginManager()
    manager.discover()

    return manager
