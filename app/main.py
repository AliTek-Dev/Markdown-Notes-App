import sys

from PySide6.QtWidgets import QApplication, QMainWindow

def main() -> None:
    app = QApplication(sys.argv)

    window = QMainWindow()
    window.setWindowTitle("Markdown Notes App")
    window.resize(1000, 700)
    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()