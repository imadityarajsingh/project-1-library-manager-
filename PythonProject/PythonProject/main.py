# main.py
from models import LibraryItem, Book, Magazine, DVD, Member

print("=== Library Manager demo ===\n")

# 0. Abstract class cannot be instantiated
try:
    LibraryItem("x", 1)
except TypeError as e:
    print("Cannot create LibraryItem directly:", e)
print()

book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("Tech Monthly", 2, 42)
dvd = DVD("The Matrix", 3, 136)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

# 1. Borrowing with error handling
print("--- 1. Borrowing an item that is already taken ---")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)
print()

# 2. Borrow-limit error and not-borrowed error
print("--- 2a. Borrow limit ---")
try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: Bob's limit is 1
except ValueError as e:
    print("Could not borrow:", e)

print("\n--- 2b. Returning something not borrowed ---")
try:
    alice.return_item(dvd)  # should fail: Alice never borrowed the DVD
except ValueError as e:
    print("Could not return:", e)

print("\n--- 2c. A successful late return ---")
try:
    fee = alice.return_item(book, days_late=4)
    print(f"Alice returned '{book.title}' 4 days late. Fee: Rs {fee}")
except ValueError as e:
    print("Could not return:", e)

print("Alice now has:", alice.borrowed_titles())
print("Bob now has:", bob.borrowed_titles())
print()

# 3. Polymorphism: one loop, no type checks
print("--- 3. Polymorphism: late fee for 3 days ---")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
print()

# 4. Class attribute shared by all objects
print("--- 4. Class attribute ---")
print("Total items created:", Book.total_items)
print("Same value via LibraryItem:", LibraryItem.total_items)
print()

# 5. Encapsulation
print("--- 5. Encapsulation ---")
try:
    print(book.__available)
except AttributeError as e:
    print("Direct access failed:", e)
print("Using is_available() instead:", book.is_available())
print(f"Is '{magazine.title}' available?", magazine.is_available())
