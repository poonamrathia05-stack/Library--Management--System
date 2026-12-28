# Library Management System (Python)

A command-line library application built with Python, Object-Oriented Programming (OOP), and CSV file handling.

## Features
- Add books with a unique ID, title, author, and quantity.
- View all books and available copies.
- Search by book title or author.
- Issue books to students.
- Return books and automatically update available quantity.
- View currently issued books.
- Save records locally in CSV files.

## Requirements
- Python 3.8 or later
- No external packages required.

## Run in VS Code
1. Extract this project folder.
2. Open `Library_Management_System` in VS Code.
3. Open the integrated terminal.
4. Run `python main.py` (or `python3 main.py`).

## Project Structure
```text
Library_Management_System/
├── main.py
├── README.md
├── .gitignore
└── data/
    ├── books.csv
    └── issued_books.csv
```

The CSV files are created automatically if they do not exist. Keep the `data` folder with the project to retain saved records.

## Concepts Used
Classes and objects, functions, lists, dictionaries, CSV file handling, exception handling, input validation, and date handling.

## Future Improvements
- Add due dates and overdue fine calculation.
- Add edit/delete book options.
- Add librarian login and a graphical interface.

## Author
Add your name here.
