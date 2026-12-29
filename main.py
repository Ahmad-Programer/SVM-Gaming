
"""SVM-Gaming - Main desktop application window."""

import sys

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)


class SVMGamingWindow(QMainWindow):
    """Main window with sidebar navigation and content pages."""

    def __init__(self):
        super().__init__()

        self.setWindowTitle("SVM-Gaming")
        self.resize(1100, 700)
        self.setMinimumSize(850, 550)

        self.setStyleSheet("""
            QMainWindow, QWidget {
                background-color: #12141C;
                color: #F1F3F9;
                font-family: Segoe UI;
                font-size: 14px;
            }

            QFrame#sidebar {
                background-color: #1B1F2B;
                border: none;
            }

            QLabel#app_title {
                color: #FFFFFF;
                font-size: 23px;
                font-weight: bold;
            }

            QLabel#page_title {
                color: #FFFFFF;
                font-size: 28px;
                font-weight: bold;
            }

            QLabel#description {
                color: #A8AEC0;
                font-size: 14px;
            }

            QPushButton {
                background-color: transparent;
                color: #C3C8D6;
                border: none;
                border-radius: 8px;
                padding: 12px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #292F40;
                color: white;
            }

            QPushButton:checked {
                background-color: #354A78;
                color: white;
                font-weight: bold;
            }
        """)

        self.create_interface()

    def create_interface(self):
        """Create the sidebar and main content area."""

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Left sidebar
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(230)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(18, 25, 18, 20)
        sidebar_layout.setSpacing(12)

        app_title = QLabel("SVM-Gaming")
        app_title.setObjectName("app_title")
        sidebar_layout.addWidget(app_title)

        subtitle = QLabel("Gesture & Voice Control")
        subtitle.setObjectName("description")
        sidebar_layout.addWidget(subtitle)

        sidebar_layout.addSpacing(30)

        # Main content pages
        self.pages = QStackedWidget()

        navigation_items = [
            ("Home", "Welcome to SVM-Gaming",
             "Control your games using hand gestures and voice commands."),
            ("Mode Selection", "Choose Your Control Mode",
             "Hand-only, voice-only, or combined control."),
            ("Device Setup", "Device Setup",
             "Configure your camera and microphone."),
            ("Game Selection", "Select a Game",
             "Choose the game you want to control."),
            ("Settings", "Settings",
             "Customize your application preferences."),
            ("Help", "Help & Support",
             "Learn how to use SVM-Gaming."),
        ]

        self.navigation_buttons = []

        for index, (button_text, page_title, description) in enumerate(
            navigation_items
        ):
            button = QPushButton(button_text)
            button.setCheckable(True)
            button.clicked.connect(
                lambda checked=False, page=index: self.show_page(page)
            )

            sidebar_layout.addWidget(button)
            self.navigation_buttons.append(button)

            page = self.create_page(page_title, description)
            self.pages.addWidget(page)

        sidebar_layout.addStretch()

        footer = QLabel("Phase 2 | Development")
        footer.setObjectName("description")
        sidebar_layout.addWidget(footer)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages, 1)

        self.show_page(0)

    def create_page(self, title, description):
        """Create a simple reusable content page."""

        page = QWidget()
        layout = QVBoxLayout(page)
        layout.setContentsMargins(45, 40, 45, 40)
        layout.setSpacing(15)

        title_label = QLabel(title)
        title_label.setObjectName("page_title")

        description_label = QLabel(description)
        description_label.setObjectName("description")
        description_label.setWordWrap(True)

        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addStretch()

        return page

    def show_page(self, index):
        """Display the selected page and highlight its button."""

        self.pages.setCurrentIndex(index)

        for button_index, button in enumerate(self.navigation_buttons):
            button.setChecked(button_index == index)


def main():
    app = QApplication(sys.argv)

    window = SVMGamingWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
