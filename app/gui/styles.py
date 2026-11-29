from string import Template


# ==========================================================
# PALETA DE COLORES
# Modificá estos valores para cambiar el tema de la aplicación.
# ==========================================================

# PALETTE = {
#     "BACKGROUND": "#1e1e2e",
#     "SURFACE": "#181825",
#     "SURFACE_HOVER": "#242438",
#     "SURFACE_ALT": "#313244",
#     "SURFACE_HOVER_ALT": "#45475a",
#     "SURFACE_ACTIVE": "#45405f",
#     "SURFACE_PRESSED": "#585b70",
#     "BORDER": "#313244",
#     "BORDER_LIGHT": "#45475a",
#     "BORDER_HOVER": "#585b70",
#     "ACCENT": "#cba6f7",
#     "ACCENT_HOVER": "#b4befe",
#     "ACCENT_STRONG": "#6448CE",
#     "ACCENT_STRONG_HOVER": "#7656E8",
#     "TEXT": "#cdd6f4",
#     "TEXT_MUTED": "#a6adc8",
#     "TEXT_SUBTLE": "#9399b2",
#     "TEXT_DISABLED": "#6c7086",
#     "TEXT_ON_ACCENT": "#1e1e2e",
#     "WHITE": "#ffffff",
#     "SUCCESS": "#a6e3a1",
#     "SUCCESS_BG": "#263b35",
#     "WARNING": "#f9e2af",
#     "INFO": "#89dceb",
#     "INFO_BG": "#263b4d",
#     "DANGER": "#f38ba8",
#     "DANGER_BG": "#49283a",
# }
PALETTE = {
    "BACKGROUND": "#101014",
    "SURFACE": "#15151c",
    "SURFACE_HOVER": "#1c1b25",
    "SURFACE_ALT": "#22212d",
    "SURFACE_HOVER_ALT": "#302d3d",
    "SURFACE_ACTIVE": "#39314f",
    "SURFACE_PRESSED": "#48405e",

    "BORDER": "#252330",
    "BORDER_LIGHT": "#353142",
    "BORDER_HOVER": "#514767",

    "ACCENT": "#b89af7",
    "ACCENT_HOVER": "#c8adff",
    "ACCENT_STRONG": "#7652c8",
    "ACCENT_STRONG_HOVER": "#8965df",

    "TEXT": "#e2dff0",
    "TEXT_MUTED": "#aaa5bd",
    "TEXT_SUBTLE": "#817b96",
    "TEXT_DISABLED": "#575365",
    "TEXT_ON_ACCENT": "#ffffff",
    "WHITE": "#ffffff",

    "SUCCESS": "#8fcea5",
    "SUCCESS_BG": "#1c3029",

    "WARNING": "#e8c98d",

    "INFO": "#83c5df",
    "INFO_BG": "#1c2c38",

    "DANGER": "#e58fa5",
    "DANGER_BG": "#38202d",
}

# ==========================================================
# HOJA DE ESTILOS
# Los valores $NOMBRE se reemplazan usando PALETTE.
# ==========================================================

_STYLE_TEMPLATE = Template(r"""
/* ========================
   PALETA GENERAL
   ======================== */



QWidget {
    color: $TEXT;
    font-family: "Ubuntu";
    font-size: 13px;
}

/* ========================
   SIDEBAR
   ======================== */

QFrame#Sidebar {
    background-color: $SURFACE;
    border: none;
}
QFrame#SidebarSeparator {
    background-color: $SURFACE_ALT;
    border: none;
    max-height: 1px;
    margin-top: 8px;
    margin-bottom: 8px;
}

QPushButton#AppTitle {
    background-color: transparent;
    color: $TEXT;
    font-size: 20px;
    font-weight: bold;
    text-align: left;
    padding: 8px 6px;
    border: none;
}

QPushButton#SidebarButton {
    background-color: transparent;
    color: $TEXT_MUTED;
    text-align: left;
    padding: 11px 14px;
    border: none;
    border-radius: 8px;
    font-weight: 500;
}

QPushButton#SidebarButton:hover {
    background-color: $SURFACE_ALT;
    color: $TEXT;
}

QPushButton#SidebarButton:checked {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
    font-weight: bold;
}

/* ========================
   TITULOS
   ======================== */

QLabel#SectionTitle {
    font-size: 23px;
    font-weight: bold;
    color: $TEXT;
}

QLabel#Muted {
    color: $TEXT_SUBTLE;
}

/* ========================
   BOTONES GENERALES
   ======================== */

QPushButton {
    background-color: $SURFACE_ALT;
    color: $TEXT;
    border: none;
    border-radius: 8px;
    padding: 9px 14px;
}

QPushButton:hover {
    background-color: $SURFACE_HOVER_ALT;
}

QPushButton:pressed {
    background-color: $SURFACE_PRESSED;
}

QPushButton:disabled {
    background-color: $SURFACE_HOVER;
    color: $TEXT_DISABLED;
}

QPushButton#Primary {
    background-color: $ACCENT;
    color: $BACKGROUND;
    font-weight: bold;
}

QPushButton#Primary:hover {
    background-color: $ACCENT_HOVER;
}

/* ========================
   CAMPOS DE TEXTO
   ======================== */

QLineEdit,
QTextEdit,
QPlainTextEdit,
QComboBox {
    background-color: $SURFACE;
    color: $TEXT;
    border: 1px solid $SURFACE_HOVER_ALT;
    border-radius: 8px;
    padding: 9px;
    selection-background-color: $SURFACE_PRESSED;
    selection-color: $WHITE;
}

QLineEdit:focus,
QTextEdit:focus,
QPlainTextEdit:focus,
QComboBox:focus {
    border: 1px solid $ACCENT;
}

QComboBox QAbstractItemView {
    background-color: $SURFACE;
    color: $TEXT;
    selection-background-color: $SURFACE_ACTIVE;
    border: 1px solid $SURFACE_HOVER_ALT;
}

/* ========================
   LISTAS
   ======================== */

QListWidget {
    background-color: $SURFACE;
    border: none;
    border-radius: 8px;
    padding: 5px;
    outline: none;
}

QListWidget::item {
    padding: 10px;
    border-radius: 6px;
}

QListWidget::item:hover {
    background-color: $SURFACE_ALT;
}

QListWidget::item:selected {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
}


/* ========================
   PESTAÑAS Y SCROLL
   ======================== */

QTabWidget::pane {
    border: none;
}

QTabBar::tab {
    background-color: $SURFACE;
    color: $TEXT_MUTED;
    padding: 9px 15px;
    border-radius: 6px;
}

QTabBar::tab:selected {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
}

/* Scroll areas */






/* ========================
   CHECKBOX
   ======================== */

QCheckBox {
    spacing: 8px;
}

QCheckBox::indicator {
    width: 17px;
    height: 17px;
}

/* ========================
   MENSAJES
   ======================== */

QMessageBox {
    background-color: $BACKGROUND;
    color: $TEXT;
}

QMessageBox QLabel {
    background-color: transparent;
    color: $TEXT;
    padding: 8px;
}

QMessageBox QDialogButtonBox {
    background-color: transparent;
    padding: 8px;
}

QMessageBox QPushButton {
    background-color: $SURFACE_ALT;
    color: $TEXT;
    border: 1px solid $SURFACE_HOVER_ALT;
    border-radius: 6px;
    padding: 9px 16px;
    min-width: 70px;
}

QMessageBox QPushButton:hover {
    background-color: $SURFACE_HOVER_ALT;
}

QMessageBox QPushButton:default {
    border: 1px solid $ACCENT;
}
/* ========================
   BIBLIOTECA
   ======================== */

QListWidget#LibraryList {
    background-color: transparent;
    border: none;
    padding: 8px;
    outline: none;
}

QListWidget#LibraryList::item {
    padding: 0px;
    border: none;
    background: transparent;
}




QListWidget#LibraryList::item:hover {
    background-color: $SURFACE_ALT;
}

QListWidget#LibraryList::item:selected {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
}
/* ========================
   MANGA CARDS
   ======================== */

QFrame#MangaCard {
    background-color: $SURFACE;
    border: 1px solid $SURFACE_ALT;
    border-radius: 10px;
}

QFrame#MangaCard:hover {
    background-color: $SURFACE_HOVER;
    border: 1px solid $ACCENT;
}

QLabel#MangaCardCover {
    border-radius: 6px;
    color: $TEXT_SUBTLE;
}

QLabel#MangaCardTitle {
    color: $TEXT;
    font-size: 13px;
    font-weight: bold;
    background: transparent;
    
}

QLabel#MangaCardOriginal {
    color: $TEXT_SUBTLE;
    font-size: 11px;
    background: transparent;
}

/* ========================
   MANGA LIST ITEMS
   ======================== */

QFrame#MangaListItem {
    background-color: $SURFACE;
    border: 1px solid transparent;
    border-radius: 9px;
}

QFrame#MangaListItem:hover {
    background-color: $SURFACE_HOVER;
    border: 1px solid $ACCENT;
}

QLabel#MangaListCover {
    background-color: $SURFACE_ALT;
    border-radius: 5px;
    color: $TEXT_SUBTLE;
}

QLabel#MangaListTitle {
    color: $TEXT;
    font-size: 14px;
    font-weight: bold;
    background: transparent;
}

QLabel#MangaListOriginal {
    color: $TEXT_SUBTLE;
    font-size: 11px;
    background: transparent;
}
/* ========================
   LIBRARY HEADER
   ======================== */

QLineEdit#LibrarySearch {
    background-color: $SURFACE;
    border: 1px solid $SURFACE_ALT;
    border-radius: 8px;
    padding: 9px 12px;
}

QLineEdit#LibrarySearch:focus {
    border: 1px solid $ACCENT;
}

QPushButton#ViewModeButton {
    background-color: $SURFACE;
    color: $TEXT_MUTED;
    border: 1px solid $SURFACE_ALT;
    border-radius: 8px;
    padding: 9px 12px;
}

QPushButton#ViewModeButton:hover {
    background-color: $SURFACE_ALT;
}

QPushButton#ViewModeButton:checked {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
    border: 1px solid $SURFACE_PRESSED;
}
/* ========================
   SELECCION DE MANGAS
   ======================== */

QFrame#MangaCard[selected="true"] {
    background-color: $SURFACE_HOVER;
    border: 1px solid $ACCENT;
}

QFrame#MangaListItem[selected="true"] {
    background-color: $SURFACE_HOVER;
    border: 1px solid $ACCENT;
}
/* =========================
   MangaView
========================= */

QLabel#MangaCover {
    background-color: $SURFACE;
    border: 1px solid $SURFACE_ALT;
    border-radius: 10px;
    color: $TEXT_SUBTLE;
}

QGroupBox#MangaSection {
    background-color: $SURFACE;
    border: 1px solid $SURFACE_ALT;
    border-radius: 10px;
    margin-top: 14px;
    padding: 12px;
    font-weight: bold;
}

QGroupBox#MangaSection::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    left: 12px;
    padding: 0 6px;
    color: $ACCENT;
}

QFrame#ChapterCard {
    background-color: $BACKGROUND;
    border: 1px solid $SURFACE_ALT;
    border-radius: 9px;
}

QFrame#ChapterCard:hover {
    border: 1px solid $SURFACE_ACTIVE;
}

QLabel#ChapterTitle {
    color: $TEXT;
    font-size: 14px;
    font-weight: bold;
    background: transparent;
}

QLabel#VersionLabel {
    color: $TEXT;
    background: transparent;
}

QLabel#VersionStatus {
    color: $TEXT_MUTED;
    background: transparent;
}

QPushButton#Secondary {
    background-color: $SURFACE_ALT;
    color: $TEXT;
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 7px 10px;
}

QPushButton#Secondary:hover {
    background-color: $SURFACE_ACTIVE;
    border: 1px solid $SURFACE_PRESSED;
}

QPushButton#Danger {
    background-color: $SURFACE_ALT;
    color: $DANGER;
    border: 1px solid transparent;
    border-radius: 7px;
    padding: 7px 10px;
}

QPushButton#Danger:hover {
    background-color: $DANGER_BG;
    border: 1px solid $DANGER;
}
QPushButton#BackButton {
    background-color: $SURFACE_ALT;
    color: $TEXT;
    border: 1px solid $SURFACE_ACTIVE;
    border-radius: 8px;
    padding: 7px 12px;
    font-weight: bold;
}

QPushButton#BackButton:hover {
    background-color: $SURFACE_ACTIVE;
    border: 1px solid $ACCENT;
    color: $ACCENT;
}

QPushButton#BackButton:pressed {
    background-color: $SURFACE_PRESSED;
}
QListWidget#MangaTitlesList {
    background: transparent;
    border: none;
    padding: 2px;
    outline: none;
}

QListWidget#MangaTitlesList::item {
    background-color: $BACKGROUND;
    color: $TEXT;
    border-radius: 5px;
    padding: 5px 8px;
    margin: 1px 0;
}

QListWidget#MangaTitlesList::item:hover {
    background-color: $SURFACE_ALT;
}

QListWidget#MangaTitlesList::item:selected {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
}
QFrame#ChapterSeparator {
    background-color: $SURFACE_ALT;
    border: none;
    max-height: 1px;
}
/* Estados de versiones */

QLabel#VersionStatus[status="pending"] {
    color: $WARNING;
    background-color: $SURFACE_ACTIVE;
    border-radius: 6px;
    padding: 4px 8px;
}

QLabel#VersionStatus[status="downloading"] {
    color: $INFO;
    background-color: $INFO_BG;
    border-radius: 6px;
    padding: 4px 8px;
}

QLabel#VersionStatus[status="completed"] {
    color: $SUCCESS;
    background-color: $SUCCESS_BG;
    border-radius: 6px;
    padding: 4px 8px;
}

QLabel#VersionStatus[status="error"] {
    color: $DANGER;
    background-color: $DANGER_BG;
    border-radius: 6px;
    padding: 4px 8px;
}
/* Scroll de MangaView */

QScrollBar:vertical {
    background-color: $SURFACE;
    width: 10px;
    border: none;
    margin: 0;
}

QScrollBar::handle:vertical {
    background-color: $SURFACE_ACTIVE;
    border-radius: 5px;
    min-height: 35px;
}

QScrollBar::handle:vertical:hover {
    background-color: $SURFACE_PRESSED;
}

QScrollBar::add-line:vertical,
QScrollBar::sub-line:vertical {
    height: 0px;
}

QScrollBar::add-page:vertical,
QScrollBar::sub-page:vertical {
    background: transparent;
}

QLabel#MangaDetailTitle {
    color: $TEXT;
    font-size: 25px;
    font-weight: bold;
}

QLabel#MangaStatus {
    background-color: $SURFACE_ALT;
    color: $ACCENT;
    border: 1px solid $SURFACE_HOVER_ALT;
    border-radius: 6px;
    padding: 5px 10px;
    max-width:200px;
}
QPushButton#LibraryFilterButton {
    background-color: #191C23;
    color: #A1A1AA;
    border: 1px solid #30343D;
    border-radius: 8px;
    padding: 8px 16px;
}

QPushButton#LibraryFilterButton:hover {
    background-color: #252932;
    color: #E5E7EB;
}

QPushButton#LibraryFilterButton:checked {
    background-color: $ACCENT_STRONG;
    color: white;
    border: 1px solid $ACCENT_STRONG_HOVER;
}

/* =========================
   PLUGINS
   ========================= */

QLabel#PluginCategoryTitle {
    color: $TEXT;
    font-size: 17px;
    font-weight: bold;
    background: transparent;
}

QLabel#PluginCategoryCount {
    background-color: $SURFACE_ALT;
    color: $ACCENT;
    border-radius: 10px;
    padding: 3px 9px;
    font-size: 11px;
    font-weight: bold;
}

QFrame#PluginSeparator {
    background-color: $SURFACE_ALT;
    border: none;
    max-height: 1px;
}





QLabel#PluginName {
    color: $TEXT;
    font-size: 15px;
    font-weight: bold;
    background: transparent;
}

QLabel#PluginVersion {
    color: $TEXT_SUBTLE;
    font-size: 11px;
    background: transparent;
}

QLabel#PluginDescription {
    color: $TEXT_MUTED;
    font-size: 12px;
    background: transparent;
}

QLabel#PluginStatus {
    border-radius: 6px;
    padding: 4px 8px;
    font-size: 11px;
    font-weight: bold;
}

QLabel#PluginStatus[status="active"] {
    background-color: $SUCCESS_BG;
    color: $SUCCESS;
}

QLabel#PluginStatus[status="inactive"] {
    background-color: $SURFACE_ALT;
    color: $TEXT_SUBTLE;
}

QPushButton#PluginToggle {
    border-radius: 7px;
    padding: 8px 12px;
    font-weight: bold;
}

QPushButton#PluginToggle[pluginState="active"] {
    background-color: $SURFACE_ALT;
    color: $DANGER;
    border: 1px solid $SURFACE_HOVER_ALT;
}

QPushButton#PluginToggle[pluginState="active"]:hover {
    background-color: $DANGER_BG;
    border: 1px solid $DANGER;
}

QPushButton#PluginToggle[pluginState="inactive"] {
    background-color: $SURFACE_ACTIVE;
    color: $ACCENT;
    border: 1px solid $SURFACE_PRESSED;
}

QPushButton#PluginToggle[pluginState="inactive"]:hover {
    background-color: $ACCENT_STRONG;
    color: white;
}

QLabel#PluginEmpty {
    color: $TEXT_DISABLED;
    font-size: 12px;
    padding: 8px 2px;
    background: transparent;
}



/* Contenedor de tarjetas */
QFrame#PluginCard {
    background-color: $SURFACE;
    border: 1px solid $SURFACE_ALT;
    border-radius: 10px;
    max-width: 360px;
}

QFrame#PluginCard:hover {
    background-color: $SURFACE_HOVER;
    border: 1px solid $ACCENT;
}


/* ==========================================
   CONTENEDORES PRINCIPALES
========================================== */

QMainWindow {
    background-color: $BACKGROUND;
}

QWidget#MainContent {
    background-color: $BACKGROUND;
}

QStackedWidget#MainPages {
    background-color: $BACKGROUND;
    border: none;
}

/* Fondo de las áreas desplazables */
QScrollArea {
    background-color: $BACKGROUND;
    border: none;
}

QScrollArea QWidget#qt_scrollarea_viewport {
    background-color: $BACKGROUND;
}

QAbstractScrollArea::viewport {
    background-color: $BACKGROUND;
    border: none;
}
/* ==========================================
   PLUGINS VIEW - CONTENEDORES
========================================== */

QWidget#PluginsView {
    background-color: $BACKGROUND;
}

QScrollArea#PluginsScrollArea {
    background-color: $BACKGROUND;
    border: none;
}

QScrollArea#PluginsScrollArea QWidget#qt_scrollarea_viewport {
    background-color: $BACKGROUND;
    border: none;
}

QWidget#PluginsContent {
    background-color: $BACKGROUND;
    border: none;
}
""")


APP_STYLE = _STYLE_TEMPLATE.substitute(PALETTE)