
from abc import ABC


class PluginBase(ABC):
    name = "Unknown"
    plugin_id = "unknown"
    version = "1.0.0"
    category = "unknown"
    description = ""

    def __init__(self):
        self.enabled = True
