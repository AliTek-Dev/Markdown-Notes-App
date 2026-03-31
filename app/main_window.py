from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget, QFrame, QVBoxLayout, QListWidget, QPushButton, QTextEdit, QMainWindow

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)
        self.note_count = 0
        self.notes_data = {}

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
        self.notes_list.currentItemChanged.connect(self.update_editor_title)

        layout.addWidget(title_label)
        layout.addWidget(self.new_note_button)
        layout.addWidget(self.notes_list)

        return frame

    def create_editor_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        self.editor_title_label = QLabel("Editor")
        self.editor = QTextEdit()
        self.editor.setPlaceholderText("Write your markdown note here...")
        self.editor.textChanged.connect(self.update_preview)

        layout.addWidget(self.editor_title_label)
        layout.addWidget(self.editor)

        return frame

    def create_preview_section(self) -> QFrame:
        frame = QFrame()
        frame.setFrameShape(QFrame.Shape.Box)

        layout = QVBoxLayout()
        frame.setLayout(layout)

        title_label = QLabel("Preview")
        self.preview = QTextEdit()
        self.preview.setPlaceholderText("Markdown preview will appear here...")
        self.preview.setReadOnly(True)

        layout.addWidget(title_label)
        layout.addWidget(self.preview)

        return frame
    
    def add_note(self) -> None:
        self.note_count += 1
        note_title = f"New Note {self.note_count}"

        self.notes_data[note_title] = ""

        self.notes_list.addItem(note_title)
        self.notes_list.setCurrentRow(self.notes_list.count() - 1)
        self.editor.clear()
        self.preview.clear()
        self.editor.setFocus()

    def update_editor_title(self, current, previous) -> None:
        if current is None:
            self.editor_title_label.setText("Editor")
            self.editor.clear()
            self.preview.clear()
            return

        note_title = current.text()
        self.editor_title_label.setText(note_title)

        note_text = self.notes_data.get(note_title, "")
        self.editor.blockSignals(True)
        self.editor.setPlainText(note_text)
        self.editor.blockSignals(False)

        self.preview.setPlainText(note_text)

    def update_preview(self) -> None:
        self.save_current_note_text()
        self.preview.setPlainText(self.editor.toPlainText())

    def save_current_note_text(self) -> None:
        current_item = self.notes_list.currentItem()

        if current_item is None:
            return

        note_title = current_item.text()
        self.notes_data[note_title] = self.editor.toPlainText()