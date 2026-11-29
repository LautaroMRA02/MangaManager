
from app.plugins.libraries.base import LibraryPlugin


class LibraryManager:

    def __init__(self):
        self.libraries = {}

    def register(self, plugin: LibraryPlugin):
        if plugin.plugin_id in self.libraries:
            raise ValueError(
                f"Biblioteca ya registrada: {plugin.plugin_id}"
            )

        self.libraries[plugin.plugin_id] = plugin
        
    def get_enabled(self):
        return [
            library
            for library in self.libraries.values()
            if library.enabled
        ]

    def get(self, plugin_id: str):
        return self.libraries.get(plugin_id)

    def get_all(self):
        return list(self.libraries.values())

    def get_ids(self):
        return list(self.libraries.keys())
