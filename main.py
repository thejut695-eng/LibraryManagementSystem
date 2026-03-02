import json
import os

# File paths
BOOKS_FILE = "books.json"
USERS_FILE = "users.json"

# ------------------- Helper Functions -------------------

def load_data(filename):
    """Load JSON data from a file"""
    if not os.path.exists(filename):
        return {}
    with open(filename, "r") as f:
        return json.load(f)

def save_data(filename, data):
    """Save data to a JSON file"""
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# ------------------- Book Management -------------------

books = load_data(BOOKS_FILE)
users = load_data(USERS_FILE)

def add_book():
    book_id = input("Enter book ID: ").strip()
    if book_id in books:
        print("Book ID already exists!")
        return
    title = input("Enter book title: ").strip()
    author = input("Enter author name: ").strip()
    books[book_id] = {"title": title, "author": author, "issued_to": None}
    save_data(BOOKS_FILE, books)
    print(f"Book '{title}' added successfully!")

def view_books():
    if not books:
        print("No books available.")
        return
    print("\n--- All Books ---")
    for book_id, info in books.items():
        status = "Available" if not info["issued_to"] else f"Issued to {info['issued_to']}"
        print(f"{book_id}: {info['title']} by {info['author']} - {status}")

def search_book():
    keyword = input("Enter book title or author to search: ").strip().lower()
    found = False
    for book_id, info in books.items():
        if keyword in info["title"].lower() or keyword in info["author"].lower():
            status = "Available" if not info["issued_to"] else f"Issued to {info['issued_to']}"
            print(f"{book_id}: {info['title']} by {info['author']} - {status}")
            found = True
    if not found:
        print("No books found with that keyword.")

# ------------------- Issue/Return Management -------------------

def issue_book():
    book_id = input("Enter book ID to issue: ").strip()
    user_name = input("Enter user name: ").strip()
    if book_id not in books:
        print("Book not found!")
        return
    if books[book_id]["issued_to"]:
        print(f"Book is already issued to {books[book_id]['issued_to']}")
        return
    books[book_id]["issued_to"] = user_name
    users[user_name] = users.get(user_name, [])
    users[user_name].append(book_id)
    save_data(BOOKS_FILE, books)
    save_data(USERS_FILE, users)
    print(f"Book '{books[book_id]['title']}' issued to {user_name} successfully!")

def return_book():
    book_id = input("Enter book ID to return: ").strip()
    if book_id not in books or not books[book_id]["issued_to"]:
        print("Book not issued or not found!")
        return
    user_name = books[book_id]["issued_to"]
    books[book_id]["issued_to"] = None
    if user_name in users and book_id in users[user_name]:
        users[user_name].remove(book_id)
    save_data(BOOKS_FILE, books)
    save_data(USERS_FILE, users)
    print(f"Book '{book_id}' returned successfully!")

def view_issued_books():
    found = False
    for book_id, info in books.items():
        if info["issued_to"]:
            print(f"{book_id}: {info['title']} issued to {info['issued_to']}")
            found = True
    if not found:
        print("No books are currently issued.")

# ------------------- Main Menu -------------------

def menu():
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Search Book")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View Issued Books")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_book()
        elif choice == "2":
            view_books()
        elif choice == "3":
            search_book()
        elif choice == "4":
            issue_book()
        elif choice == "5":
            return_book()
        elif choice == "6":
            view_issued_books()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please try again.")

if __name__ == "__main__":
    menu()