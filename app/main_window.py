import markdown

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QLabel, QHBoxLayout, QWidget, QFrame, QVBoxLayout, QListWidget, QPushButton, QTextEdit, QMainWindow, QListWidgetItem

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)

        self.note_count = 0
        self.notes_data = {}
        self.current_note_id = None
        self.is_updating_ui = False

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
        self.delete_note_button = QPushButton("Delete Note")
        self.notes_list = QListWidget()

        self.new_note_button.clicked.connect(self.add_note)
        self.delete_note_button.clicked.connect(self.delete_current_note)
        self.notes_list.currentItemChanged.connect(self.load_selected_note)

        layout.addWidget(title_label)
        layout.addWidget(self.new_note_button)
        layout.addWidget(self.delete_note_button)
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
        self.editor.textChanged.connect(self.handle_editor_text_changed)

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
        note_id = self.note_count

        self.notes_data[note_id] = {
            "title": f"Untitled {note_id}",
            "content": "",
        }

        item = QListWidgetItem(self.notes_data[note_id]["title"])
        item.setData(Qt.ItemDataRole.UserRole, note_id)

        self.notes_list.addItem(item)
        self.notes_list.setCurrentItem(item)
        self.editor.setFocus()

    def load_selected_note(self, current, previous) -> None:
        if current is None:
            self.current_note_id = None
            self.editor_title_label.setText("Editor")
            self.editor.clear()
            self.preview.clear()
            return

        note_id = current.data(Qt.ItemDataRole.UserRole)
        note = self.notes_data[note_id]

        self.current_note_id = note_id
        self.is_updating_ui = True

        self.editor_title_label.setText(note["title"])
        self.editor.setPlainText(note["content"])
        self.preview.setHtml(markdown.markdown(note["content"]))

        self.is_updating_ui = False

    def handle_editor_text_changed(self) -> None:
        if self.is_updating_ui or self.is_deleting_note:
            return

        if self.current_note_id is None:
            self.add_note()
            return

        content = self.editor.toPlainText()
        title = self.extract_title_from_content(content)

        self.notes_data[self.current_note_id]["title"] = title
        self.notes_data[self.current_note_id]["content"] = content

        current_item = self.notes_list.currentItem()

        if current_item is not None:
            current_item.setText(title)

        self.editor_title_label.setText(title)
        self.preview.setHtml(markdown.markdown(content))

    def extract_title_from_content(self, content: str) -> str:
        lines = content.splitlines()

        for line in lines:
            cleaned_line = line.strip()

            if not cleaned_line:
                continue

            cleaned_line = cleaned_line.lstrip("#").strip()
            cleaned_line = cleaned_line.strip("*_`>~- ")

            if cleaned_line:
                return cleaned_line

        if self.current_note_id is None:
            return "Untitled"

        return f"Untitled {self.current_note_id}"
    
    def delete_current_note(self) -> None:
        current_item = self.notes_list.currentItem()

        if current_item is None:
            return

        self.is_deleting_note = True

        note_id = current_item.data(Qt.ItemDataRole.UserRole)
        row = self.notes_list.row(current_item)

        del self.notes_data[note_id]
        self.notes_list.takeItem(row)

        if self.notes_list.count() == 0:
            self.current_note_id = None
            self.editor_title_label.setText("Editor")
            self.editor.clear()
            self.preview.clear()
            self.is_deleting_note = False
            return

        next_row = min(row, self.notes_list.count() - 1)
        self.notes_list.setCurrentRow(next_row)

        self.is_deleting_note = False