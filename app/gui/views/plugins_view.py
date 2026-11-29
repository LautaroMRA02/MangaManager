
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QGridLayout,
    QLabel,
    QPushButton,
    QFrame,
    QScrollArea,
)
from PySide6.QtCore import Signal


class PluginsView(QWidget):

    plugins_changed = Signal()

    def __init__(self, plugin_manager, parent=None):
        super().__init__(parent)
        self.setObjectName("PluginsView")
        self.plugin_manager = plugin_manager

        self.setup_ui()
        self.load_plugins()

    def setup_ui(self):
        root = QVBoxLayout(self)
        root.setContentsMargins(24, 24, 24, 24)
        root.setSpacing(20)

        # Encabezado
        header = QVBoxLayout()
        header.setSpacing(5)

        title = QLabel("Administrar plugins")
        title.setObjectName("SectionTitle")
        header.addWidget(title)

        subtitle = QLabel(
            "Gestioná las extensiones y herramientas de Manga Manager."
        )
        subtitle.setObjectName("Muted")
        header.addWidget(subtitle)

        root.addLayout(header)

        # Contenido desplazable
        self.scroll = QScrollArea()
        self.scroll.setObjectName("PluginsScrollArea")
        self.scroll.setWidgetResizable(True)
        self.scroll.setFrameShape(QFrame.Shape.NoFrame)

        self.content = QWidget()
        self.content.setObjectName("PluginsContent")

        self.content_layout = QVBoxLayout(self.content)
        self.content_layout.setContentsMargins(2, 8, 8, 8)
        self.content_layout.setSpacing(28)

        self.scroll.setWidget(self.content)
        root.addWidget(self.scroll)

    def load_plugins(self):
        # Limpiar contenido anterior
        while self.content_layout.count():
            item = self.content_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        categories = [
            ("libraries", "Bibliotecas"),
            ("scraping", "Scraping"),
            ("editing", "Edición"),
            ("media", "Medios y proyectos"),
        ]

        for category_id, category_name in categories:
            plugins = self.plugin_manager.get_by_category(
                category_id
            )

            section = QWidget()
            section_layout = QVBoxLayout(section)
            section_layout.setContentsMargins(0, 0, 0, 0)
            section_layout.setSpacing(14)

            # Encabezado de categoría
            header = QHBoxLayout()

            title = QLabel(category_name)
            title.setObjectName("PluginCategoryTitle")
            header.addWidget(title)

            count = QLabel(str(len(plugins)))
            count.setObjectName("PluginCategoryCount")
            header.addWidget(count)

            header.addStretch()

            section_layout.addLayout(header)

            # Separador
            separator = QFrame()
            separator.setFrameShape(QFrame.Shape.HLine)
            separator.setObjectName("PluginSeparator")
            section_layout.addWidget(separator)

            if plugins:
                grid = QGridLayout()
                grid.setSpacing(14)

                for index, plugin in enumerate(plugins):
                    row = index // 3
                    column = index % 3

                    card = self.create_plugin_card(plugin)
                    grid.addWidget(card, row, column)

                section_layout.addLayout(grid)

            else:
                empty = QLabel(
                    "No hay plugins instalados en esta categoría."
                )
                empty.setObjectName("PluginEmpty")
                section_layout.addWidget(empty)

            self.content_layout.addWidget(section)

        self.content_layout.addStretch()

    def create_plugin_card(self, plugin):
        card = QFrame()
        card.setObjectName("PluginCard")
        card.setMinimumHeight(190)

        layout = QVBoxLayout(card)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(10)

        # Nombre y estado
        header = QHBoxLayout()
        header.setSpacing(8)

        name = QLabel(plugin.name)
        name.setObjectName("PluginName")
        name.setWordWrap(True)
        header.addWidget(name, 1)

        status = QLabel(
            "Activo" if plugin.enabled else "Inactivo"
        )
        status.setObjectName("PluginStatus")
        status.setProperty(
            "status",
            "active" if plugin.enabled else "inactive"
        )
        header.addWidget(status, 0)

        layout.addLayout(header)

        # Versión
        version = QLabel(f"Versión {plugin.version}")
        version.setObjectName("PluginVersion")
        layout.addWidget(version)

        # Descripción
        description = QLabel(
            plugin.description or "Sin descripción disponible."
        )
        description.setWordWrap(True)
        description.setObjectName("PluginDescription")
        layout.addWidget(description, 1)

        # Botón de activación
        toggle = QPushButton(
            "Desactivar" if plugin.enabled else "Activar"
        )
        toggle.setObjectName("PluginToggle")
        toggle.setProperty(
            "pluginState",
            "active" if plugin.enabled else "inactive"
        )

        toggle.clicked.connect(
            lambda checked=False, p=plugin:
            self.toggle_plugin(p)
        )

        layout.addWidget(toggle)

        return card

    def toggle_plugin(self, plugin):
        if plugin.enabled:
            self.plugin_manager.disable(plugin.plugin_id)
        else:
            self.plugin_manager.enable(plugin.plugin_id)

        self.plugins_changed.emit()
        self.load_plugins()
