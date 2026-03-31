import re
import sqlite3
from pathlib import Path

import markdown
from PySide6.QtCore import Qt
from PySide6.QtWidgets import (QFrame, QHBoxLayout, QLabel, QListWidget, QListWidgetItem, QMainWindow, QPushButton, QTextEdit, QVBoxLayout, QWidget)

class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Markdown Notes App")
        self.resize(1000, 700)

        self.note_count = 0
        self.notes_data = {}
        self.current_note_id = None
        self.is_updating_ui = False
        self.is_deleting_note = False

        self.db_path = Path(__file__).resolve().parent.parent / "notes.db"
        self.connection = sqlite3.connect(self.db_path)
        self.setup_database()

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

        self.load_notes_from_database()

    def setup_database(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                content TEXT NOT NULL
            )
            """
        )
        self.connection.commit()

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

        note = {
            "title": f"Untitled {note_id}",
            "content": "",
        }

        self.notes_data[note_id] = note
        self.insert_note_into_database(note_id, note["title"], note["content"])

        item = QListWidgetItem(note["title"])
        item.setData(Qt.ItemDataRole.UserRole, note_id)

        self.notes_list.addItem(item)
        self.notes_list.setCurrentItem(item)
        self.editor.setFocus()

    def create_note_from_editor_content(self, content: str) -> None:
        self.note_count += 1
        note_id = self.note_count
        title = self.extract_title_from_content(content, note_id)

        note = {
            "title": title,
            "content": content,
        }

        self.notes_data[note_id] = note
        self.insert_note_into_database(note_id, title, content)

        item = QListWidgetItem(title)
        item.setData(Qt.ItemDataRole.UserRole, note_id)

        self.is_updating_ui = True
        self.notes_list.addItem(item)
        self.notes_list.setCurrentItem(item)
        self.current_note_id = note_id
        self.editor_title_label.setText(title)
        self.preview.setHtml(markdown.markdown(content))
        self.is_updating_ui = False

    def load_selected_note(self, current, previous) -> None:
        if current is None:
            self.current_note_id = None
            self.editor_title_label.setText("Editor")

            self.is_updating_ui = True
            self.editor.clear()
            self.preview.clear()
            self.is_updating_ui = False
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

        content = self.editor.toPlainText()

        if self.current_note_id is None:
            if not content.strip():
                self.preview.clear()
                return

            self.create_note_from_editor_content(content)
            return

        note_id = self.current_note_id
        title = self.extract_title_from_content(content, note_id)

        self.notes_data[note_id]["title"] = title
        self.notes_data[note_id]["content"] = content

        current_item = self.notes_list.currentItem()
        if current_item is not None:
            current_item.setText(title)

        self.editor_title_label.setText(title)
        self.preview.setHtml(markdown.markdown(content))
        self.update_note_in_database(note_id, title, content)

    def delete_current_note(self) -> None:
        current_item = self.notes_list.currentItem()

        if current_item is None:
            return

        self.is_deleting_note = True

        note_id = current_item.data(Qt.ItemDataRole.UserRole)
        row = self.notes_list.row(current_item)

        if note_id in self.notes_data:
            del self.notes_data[note_id]

        self.delete_note_from_database(note_id)
        self.notes_list.takeItem(row)

        if self.notes_list.count() == 0:
            self.current_note_id = None
            self.editor_title_label.setText("Editor")

            self.is_updating_ui = True
            self.editor.clear()
            self.preview.clear()
            self.is_updating_ui = False

            self.is_deleting_note = False
            return

        next_row = min(row, self.notes_list.count() - 1)
        self.notes_list.setCurrentRow(next_row)

        self.is_deleting_note = False

    def extract_title_from_content(self, content: str, note_id: int) -> str:
        lines = content.splitlines()

        for line in lines:
            cleaned_line = line.strip()

            if not cleaned_line:
                continue

            cleaned_line = re.sub(r"^\s*#+\s*", "", cleaned_line)
            cleaned_line = cleaned_line.strip("*_`>~- ").strip()

            if cleaned_line:
                return cleaned_line

        return f"Untitled {note_id}"

    def insert_note_into_database(self, note_id: int, title: str, content: str) -> None:
        cursor = self.connection.cursor()
        cursor.execute(
            "INSERT INTO notes (id, title, content) VALUES (?, ?, ?)",
            (note_id, title, content),
        )
        self.connection.commit()

    def update_note_in_database(self, note_id: int, title: str, content: str) -> None:
        cursor = self.connection.cursor()
        cursor.execute(
            "UPDATE notes SET title = ?, content = ? WHERE id = ?",
            (title, content, note_id),
        )
        self.connection.commit()

    def delete_note_from_database(self, note_id: int) -> None:
        cursor = self.connection.cursor()
        cursor.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.connection.commit()

    def load_notes_from_database(self) -> None:
        cursor = self.connection.cursor()
        cursor.execute("SELECT id, title, content FROM notes ORDER BY id")
        rows = cursor.fetchall()

        for note_id, title, content in rows:
            self.notes_data[note_id] = {
                "title": title,
                "content": content,
            }

            item = QListWidgetItem(title)
            item.setData(Qt.ItemDataRole.UserRole, note_id)
            self.notes_list.addItem(item)

            if note_id > self.note_count:
                self.note_count = note_id

        if self.notes_list.count() > 0:
            self.notes_list.setCurrentRow(0)

    def closeEvent(self, event) -> None:
        self.connection.close()
        super().closeEvent(event)