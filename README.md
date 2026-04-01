# Markdown Notes App

A desktop markdown notes application built with Python and PySide6.

## Overview

This Markdown Notes App is a small desktop application for creating, editing, previewing, and deleting markdown notes.

The project was built to practice desktop application development, GUI programming with PySide6, local data storage with SQLite, and clean project structure.

## Features

- Create notes
- Delete notes
- Write notes in markdown
- Live markdown preview
- Automatic note title generation from the first line
- Automatic note creation when typing into an empty editor
- Local SQLite storage
- Notes persist after closing the app

## Technologies Used

- Python
- PySide6
- SQLite
- markdown

## How It Works

Each note is stored locally in a SQLite database.

The note title is automatically generated from the first non-empty line in the editor. Markdown syntax such as `#` is cleaned so the title is displayed in a readable format in the notes list.

The editor on the left side is connected to a live preview on the right side. While typing markdown, the content is converted to HTML and displayed as formatted preview.

## Installation

1. Clone the repository
2. Open the project folder in VS Code
3. Create a virtual environment
4. Install the dependencies

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run the Application

```bash
python app/main.py
```

## Screenshots

![App Screenshot](screenshots/app-main.png)
