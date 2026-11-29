
from PySide6.QtCore import Qt, Signal
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLineEdit,
    QPushButton,
    QListWidget,
    QListWidgetItem,
    QLabel,
    QMessageBox,
    QButtonGroup,
)

from app.core.library_manager import LibraryManager


class SourceSearchView(QWidget):

    manga_selected = Signal(object)

    def __init__(
        self,
        library_manager: LibraryManager,
        parent=None
    ):
        super().__init__(parent)

        self.library_manager = library_manager
        self.current_library = None

        self.setup_ui()
        self.load_libraries()

    def setup_ui(self):
        layout = QVBoxLayout(self)

        # Buscador
        search_layout = QHBoxLayout()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText(
            "Buscar manga..."
        )

        self.search_button = QPushButton("Buscar")
        self.search_button.clicked.connect(
            self.search_manga
        )

        self.search_input.returnPressed.connect(
            self.search_manga
        )

        search_layout.addWidget(self.search_input)
        search_layout.addWidget(self.search_button)

        layout.addLayout(search_layout)

        # Filtros de bibliotecas
        self.library_buttons_layout = QHBoxLayout()
        self.library_buttons_layout.setSpacing(8)

        self.library_button_group = QButtonGroup(self)
        self.library_button_group.setExclusive(True)

        layout.addLayout(self.library_buttons_layout)

        # Resultados
        self.results_list = QListWidget()
        self.results_list.itemDoubleClicked.connect(
            self.select_manga
        )

        layout.addWidget(self.results_list)

        # Seleccionar manga
        self.select_button = QPushButton(
            "Seleccionar manga"
        )
        self.select_button.clicked.connect(
            self.select_current
        )

        layout.addWidget(self.select_button)

    def load_libraries(self):
        # Eliminar botones anteriores
        while self.library_buttons_layout.count():
            item = self.library_buttons_layout.takeAt(0)
            widget = item.widget()

            if widget:
                self.library_button_group.removeButton(widget)
                widget.deleteLater()

        # Obtener bibliotecas habilitadas
        libraries = self.library_manager.get_enabled()

        self.current_library = None
        self.results_list.clear()

        self.search_button.setEnabled(bool(libraries))

        for index, library in enumerate(libraries):
            button = QPushButton(library.name)
            button.setCheckable(True)
            button.setObjectName("LibraryFilterButton")

            self.library_button_group.addButton(
                button,
                index
            )

            self.library_buttons_layout.addWidget(button)

            button.clicked.connect(
                lambda checked, plugin_id=library.plugin_id:
                self.change_library(plugin_id)
            )

        if libraries:
            first_button = self.library_button_group.button(0)
            first_button.setChecked(True)

            self.change_library(
                libraries[0].plugin_id
            )

        else:
            self.results_list.clear()

    def refresh_libraries(self):
        self.load_libraries()

    def change_library(self, plugin_id):
        library = self.library_manager.get(plugin_id)

        if library is None or not library.enabled:
            self.current_library = None
            self.results_list.clear()
            self.search_button.setEnabled(False)
            return

        self.current_library = library
        self.results_list.clear()
        self.search_button.setEnabled(True)

    def search_manga(self):
        query = self.search_input.text().strip()

        if not query or self.current_library is None:
            return

        # Comprobar que la biblioteca siga habilitada
        if not self.current_library.enabled:
            self.refresh_libraries()
            return

        self.results_list.clear()

        self.search_button.setEnabled(False)
        self.search_button.setText("Buscando...")

        try:
            results = self.current_library.search(query)

            # Verificar que la biblioteca siga seleccionada
            if (
                self.current_library is None
                or not self.current_library.enabled
            ):
                return

            for manga in results:
                item = QListWidgetItem(manga.title)
                item.setData(
                    Qt.ItemDataRole.UserRole,
                    manga
                )

                self.results_list.addItem(item)

        except Exception as error:
            QMessageBox.critical(
                self,
                "Error de búsqueda",
                str(error)
            )

        finally:
            self.search_button.setText("Buscar")
            self.search_button.setEnabled(
                self.current_library is not None
                and self.current_library.enabled
            )

    def select_current(self):
        item = self.results_list.currentItem()

        if item is None:
            return

        manga = item.data(Qt.ItemDataRole.UserRole)
        self.manga_selected.emit(manga)

    def select_manga(self, item):
        manga = item.data(Qt.ItemDataRole.UserRole)
        self.manga_selected.emit(manga)
