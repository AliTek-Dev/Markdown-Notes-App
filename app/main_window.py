from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget, QFrame, QVBoxLayout, QListWidget, QPushButton, QTextEdit, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)
        self.note_count = 0

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        
        notes_section = self.create_notes_section()
        editor_section = self.create_editor_section()
        preview_section = self.create_preview_section()

        main_layout.addWidget(notes_section)
        main_layout.addWidget(editor_section)
        main_layout.addWidget(preview_section)

        main_layout.setStretch(0, 1)
        main_layout.setStretch(1, 2)
        main_layout.setStretch(2, 2)
    
    def create_notes_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        title_label = QLabel("Notes")
        self.new_note_button = QPushButton("New Note")
        self.notes_list = QListWidget()

        self.new_note_button.clicked.connect(self.add_note)

        layout.addWidget(title_label)
        layout.addWidget(self.new_note_button)
        layout.addWidget(self.notes_list)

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

    def create_preview_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        title_label = QLabel("Preview")
        preview = QTextEdit()
        preview.setPlaceholderText("Markdown preview will appear here...")
        preview.setReadOnly(True)

        layout.addWidget(title_label)
        layout.addWidget(preview)

        return frame
    
    def add_note(self) -> None:
        self.note_count += 1
        self.notes_list.addItem(f"New Note{self.note_count}")