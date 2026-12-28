"""
Library Management System
Run with: python main.py
Uses Python OOP and CSV file handling.
"""
import csv
import os
from datetime import date

DATA_DIR = "data"
BOOKS_FILE = os.path.join(DATA_DIR, "books.csv")
ISSUED_FILE = os.path.join(DATA_DIR, "issued_books.csv")


class Library:
    def __init__(self):
        os.makedirs(DATA_DIR, exist_ok=True)
        self.create_files()

    def create_files(self):
        if not os.path.exists(BOOKS_FILE):
            with open(BOOKS_FILE, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(["Book ID", "Title", "Author", "Quantity"])
        if not os.path.exists(ISSUED_FILE):
            with open(ISSUED_FILE, "w", newline="", encoding="utf-8") as f:
                csv.writer(f).writerow(
                    ["Book ID", "Student Name", "Issue Date", "Return Date", "Status"]
                )

    def read_csv(self, filename):
        with open(filename, "r", newline="", encoding="utf-8") as f:
            return list(csv.DictReader(f))

    def write_csv(self, filename, fields, rows):
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=fields)
            writer.writeheader()
            writer.writerows(rows)

    def add_book(self):
        print("\n--- Add New Book ---")
        book_id = input("Book ID: ").strip()
        title = input("Book title: ").strip()
        author = input("Author: ").strip()
        if not all([book_id, title, author]):
            print("Book ID, title, and author are required.")
            return
        try:
            quantity = int(input("Quantity: "))
            if quantity <= 0:
                raise ValueError
        except ValueError:
            print("Enter a valid quantity greater than zero.")
            return

        books = self.read_csv(BOOKS_FILE)
        if any(b["Book ID"].lower() == book_id.lower() for b in books):
            print("That Book ID already exists.")
            return
        books.append({"Book ID": book_id, "Title": title,
                      "Author": author, "Quantity": str(quantity)})
        self.write_csv(BOOKS_FILE, ["Book ID", "Title", "Author", "Quantity"], books)
        print("Book added successfully!")

    def view_books(self):
        books = self.read_csv(BOOKS_FILE)
        print("\n--- All Books ---")
        if not books:
            print("No books found.")
            return
        print(f"{'ID':<12}{'TITLE':<30}{'AUTHOR':<25}{'AVAILABLE':<10}")
        print("-" * 77)
        for b in books:
            print(f"{b['Book ID']:<12}{b['Title'][:28]:<30}"
                  f"{b['Author'][:23]:<25}{b['Quantity']:<10}")

    def search_book(self):
        term = input("Enter title or author to search: ").strip().lower()
        if not term:
            print("Please enter a search term.")
            return
        results = [b for b in self.read_csv(BOOKS_FILE)
                   if term in b["Title"].lower() or term in b["Author"].lower()]
        if not results:
            print("No matching books found.")
        for b in results:
            print(f"ID: {b['Book ID']} | {b['Title']} | {b['Author']} "
                  f"| Available: {b['Quantity']}")

    def issue_book(self):
        book_id = input("Book ID to issue: ").strip()
        student = input("Student name: ").strip()
        if not book_id or not student:
            print("Book ID and student name are required.")
            return
        books = self.read_csv(BOOKS_FILE)
        book = next((b for b in books if b["Book ID"].lower() == book_id.lower()), None)
        if book is None:
            print("Book not found.")
            return
        if int(book["Quantity"]) < 1:
            print("No copies are currently available.")
            return
        book["Quantity"] = str(int(book["Quantity"]) - 1)
        self.write_csv(BOOKS_FILE, ["Book ID", "Title", "Author", "Quantity"], books)

        issues = self.read_csv(ISSUED_FILE)
        issues.append({"Book ID": book["Book ID"], "Student Name": student,
                       "Issue Date": date.today().isoformat(),
                       "Return Date": "", "Status": "Issued"})
        self.write_csv(ISSUED_FILE,
                       ["Book ID", "Student Name", "Issue Date", "Return Date", "Status"],
                       issues)
        print(f"'{book['Title']}' issued to {student}.")

    def return_book(self):
        book_id = input("Book ID to return: ").strip()
        student = input("Student name: ").strip()
        issues = self.read_csv(ISSUED_FILE)
        record = next((r for r in issues
                       if r["Book ID"].lower() == book_id.lower()
                       and r["Student Name"].lower() == student.lower()
                       and r["Status"] == "Issued"), None)
        if record is None:
            print("No active issue record found for these details.")
            return
        record["Status"] = "Returned"
        record["Return Date"] = date.today().isoformat()
        self.write_csv(ISSUED_FILE,
                       ["Book ID", "Student Name", "Issue Date", "Return Date", "Status"],
                       issues)
        books = self.read_csv(BOOKS_FILE)
        book = next((b for b in books if b["Book ID"].lower() == book_id.lower()), None)
        if book:
            book["Quantity"] = str(int(book["Quantity"]) + 1)
            self.write_csv(BOOKS_FILE, ["Book ID", "Title", "Author", "Quantity"], books)
        print("Book returned successfully!")

    def view_issued(self):
        records = [r for r in self.read_csv(ISSUED_FILE) if r["Status"] == "Issued"]
        print("\n--- Currently Issued Books ---")
        if not records:
            print("No books are currently issued.")
            return
        for r in records:
            print(f"Book ID: {r['Book ID']} | Student: {r['Student Name']} "
                  f"| Issue date: {r['Issue Date']}")

    def run(self):
        while True:
            print("\n========== LIBRARY MANAGEMENT SYSTEM ==========")
            print("1. Add New Book")
            print("2. View All Books")
            print("3. Search Book")
            print("4. Issue Book")
            print("5. Return Book")
            print("6. View Currently Issued Books")
            print("7. Exit")
            choice = input("Choose (1-7): ").strip()
            if choice == "1":
                self.add_book()
            elif choice == "2":
                self.view_books()
            elif choice == "3":
                self.search_book()
            elif choice == "4":
                self.issue_book()
            elif choice == "5":
                self.return_book()
            elif choice == "6":
                self.view_issued()
            elif choice == "7":
                print("Thank you for using the Library Management System!")
                break
            else:
                print("Invalid choice. Enter a number from 1 to 7.")


if __name__ == "__main__":
    Library().run()
