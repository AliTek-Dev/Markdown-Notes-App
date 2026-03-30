from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)

        notes_label = QLabel("Notes List")
        editor_label = QLabel("Editor")
        preview_label = QLabel("Preview")

        main_layout.addWidget(notes_label)
        main_layout.addWidget(editor_label)
        main_layout.addWidget(preview_label)