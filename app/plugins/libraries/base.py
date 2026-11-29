
from abc import abstractmethod

from app.plugins.plugin_base import PluginBase
from app.plugins.base import MangaSearchResult


class LibraryPlugin(PluginBase):
    category = "libraries"

    @abstractmethod
    def search(self, query: str) -> list[MangaSearchResult]:
        pass
