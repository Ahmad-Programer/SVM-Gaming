"""Application entry point for SVM-Gaming.

Phase 1 intentionally opens an empty main window. UI screens and device
services will be added in later phases.
"""

import sys

from PySide6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):
    """Minimal main window used to verify the PySide6 application skeleton."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("SVM-Gaming")
        self.resize(1100, 700)


def main() -> int:
    """Create the Qt application and start its event loop."""
    app = QApplication(sys.argv)
    app.setApplicationName("SVM-Gaming")

    window = MainWindow()
    window.show()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
