
import importlib
import inspect
import pkgutil

from app.plugins import libraries, scraping, editing, media
from app.plugins.plugin_base import PluginBase


class PluginManager:

    def __init__(self):
        self.plugins = {}

    def register(self, plugin):
        if plugin.plugin_id in self.plugins:
            raise ValueError(
                f"Plugin ya registrado: {plugin.plugin_id}"
            )

        self.plugins[plugin.plugin_id] = plugin

    def get(self, plugin_id):
        return self.plugins.get(plugin_id)

    def get_all(self):
        return list(self.plugins.values())

    def get_by_category(self, category):
        return [
            plugin
            for plugin in self.plugins.values()
            if plugin.category == category
        ]

    def enable(self, plugin_id):
        plugin = self.get(plugin_id)

        if plugin:
            plugin.enabled = True

    def disable(self, plugin_id):
        plugin = self.get(plugin_id)

        if plugin:
            plugin.enabled = False

    def discover(self):
        categories = [
            libraries,
            scraping,
            editing,
            media,
        ]

        for package in categories:
            for module_info in pkgutil.walk_packages(
                package.__path__,
                prefix=f"{package.__name__}."
            ):
                try:
                    module = importlib.import_module(
                        module_info.name
                    )

                    for _, plugin_class in inspect.getmembers(
                        module, inspect.isclass
                    ):
                        if (
                            issubclass(plugin_class, PluginBase)
                            and plugin_class is not PluginBase
                            and plugin_class.__module__ == module.__name__
                            and not inspect.isabstract(plugin_class)
                        ):
                            plugin = plugin_class()

                            if plugin.plugin_id not in self.plugins:
                                self.register(plugin)

                except Exception as error:
                    print(
                        f"[PluginManager] Error cargando "
                        f"{module_info.name}: {error}"
                    )

        return self.get_all()
