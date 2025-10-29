class BookNode:
    def __init__(self, book_id, title, author, status="Available"):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.status = status
        self.next = None

class BookList:
    def __init__(self):
        self.head = None

    def insertBook(self, book_id, title, author):
        new_book = BookNode(book_id, title, author)
        if not self.head:
            self.head = new_book
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_book
        print(f" Book '{title}' added successfully!")

    def deleteBook(self, book_id):
        current = self.head
        prev = None
        while current:
            if current.book_id == book_id:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                print(f" Book '{current.title}' deleted successfully!")
                return
            prev = current
            current = current.next
        print("⚠️ Book not found!")

    def searchBook(self, book_id):
        current = self.head
        while current:
            if current.book_id == book_id:
                return current
            current = current.next
        return None

    def displayBooks(self):
        if not self.head:
            print(" No books in the library.")
            return
        print("\n Current Library Books:")
        print("-" * 50)
        current = self.head
        while current:
            print(f"Book ID: {current.book_id} | Title: {current.title} | "
                  f"Author: {current.author} | Status: {current.status}")
            current = current.next
        print("-" * 50)

class TransactionStack:
    def __init__(self):
        self.stack = []

    def push(self, transaction):
        self.stack.append(transaction)

    def pop(self):
        if not self.is_empty():
            return self.stack.pop()
        else:
            print(" No transactions to undo.")
            return None

    def is_empty(self):
        return len(self.stack) == 0

    def viewTransactions(self):
        if not self.stack:
            print(" No transactions yet.")
            return
        print("\n Recent Transactions:")
        print("-" * 50)
        for t in reversed(self.stack):
            print(t)
        print("-" * 50)

class LibrarySystem:
    def __init__(self):
        self.bookList = BookList()
        self.transactionStack = TransactionStack()

    def issueBook(self, book_id):
        book = self.bookList.searchBook(book_id)
        if not book:
            print(" Book not found!")
            return
        if book.status == "Issued":
            print("Book already issued.")
            return
        book.status = "Issued"
        self.transactionStack.push(("issue", book_id))
        print(f" Book '{book.title}' has been issued.")

    def returnBook(self, book_id):
        book = self.bookList.searchBook(book_id)
        if not book:
            print(" Book not found!")
            return
        if book.status == "Available":
            print(" Book is already available.")
            return
        book.status = "Available"
        self.transactionStack.push(("return", book_id))
        print(f" Book '{book.title}' has been returned.")

    def undoTransaction(self):
        last_transaction = self.transactionStack.pop()
        if not last_transaction:
            return
        action, book_id = last_transaction
        book = self.bookList.searchBook(book_id)
        if not book:
            print(" Book record missing, cannot undo.")
            return

        if action == "issue":
            book.status = "Available"
            print(f"Undo successful: Book '{book.title}' is now Available again.")
        elif action == "return":
            book.status = "Issued"
            print(f"Undo successful: Book '{book.title}' is now Issued again.")

    def displayBooks(self):
        self.bookList.displayBooks()

    def viewTransactions(self):
        self.transactionStack.viewTransactions()

def main():
    system = LibrarySystem()

    while True:
        print("""
========= Library Management System =========
1. Insert Book
2. Delete Book
3. Search Book
4. Display All Books
5. Issue Book
6. Return Book
7. Undo Last Transaction
8. View Transactions
9. Exit
===============================================
""")
        choice = input("Enter your choice: ")

        if choice == '1':
            book_id = int(input("Enter Book ID: "))
            title = input("Enter Book Title: ")
            author = input("Enter Author Name: ")
            system.bookList.insertBook(book_id, title, author)

        elif choice == '2':
            book_id = int(input("Enter Book ID to delete: "))
            system.bookList.deleteBook(book_id)

        elif choice == '3':
            book_id = int(input("Enter Book ID to search: "))
            book = system.bookList.searchBook(book_id)
            if book:
                print(f"Found → {book.title} by {book.author} ({book.status})")
            else:
                print("Book not found.")

        elif choice == '4':
            system.displayBooks()

        elif choice == '5':
            book_id = int(input("Enter Book ID to issue: "))
            system.issueBook(book_id)

        elif choice == '6':
            book_id = int(input("Enter Book ID to return: "))
            system.returnBook(book_id)

        elif choice == '7':
            system.undoTransaction()

        elif choice == '8':
            system.viewTransactions()

        elif choice == '9':
            print("👋 Exiting Library Management System. Goodbye!")
            break

        else:
            print("⚠️ Invalid choice. Try again!")

if __name__ == "__main__":
    main()
