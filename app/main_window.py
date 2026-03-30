from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget, QFrame, QVBoxLayout, QListWidget, QPushButton, QTextEdit, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        
        notes_section = self.create_notes_section()
        editor_section = self.create_editor_section()
        preview_section = self.create_section("Preview")

        main_layout.addWidget(notes_section)
        main_layout.addWidget(editor_section)
        main_layout.addWidget(preview_section)
    
    def create_notes_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        title_label = QLabel("Notes")
        new_note_button = QPushButton("New Note")
        notes_list = QListWidget()

        layout.addWidget(title_label)
        layout.addWidget(new_note_button)
        layout.addWidget(notes_list)

        return frame

    def create_editor_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        title_label = QLabel("Editor")
        editor = QTextEdit()
        editor.setPlaceholderText("Write your markdown note here...")

        layout.addWidget(title_label)
        layout.addWidget(editor)

        return frame

    def create_section(self, title: str) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        label = QLabel(title)
        layout.addWidget(label)

        return frame