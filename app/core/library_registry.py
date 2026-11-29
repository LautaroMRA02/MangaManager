
from app.core.library_manager import LibraryManager


def create_library_manager(plugin_manager):
    manager = LibraryManager()

    for plugin in plugin_manager.get_by_category("libraries"):
        manager.register(plugin)

    return manager
