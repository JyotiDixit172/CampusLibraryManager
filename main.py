# main.py
from models import Book, Magazine, DVD, Member, LibraryItem

print("=== Campus Library Manager ===\n")

# Create one of each item type and two members
book = Book("Python 101", 1, "A. Rao")
magazine = Magazine("National Geographic", 2, 245)
dvd = DVD("Inception", 3, 148)

alice = Member("Alice", 101)
bob = Member("Bob", 102, max_items=1)

print("Items in the catalogue:")
print(" ", book.describe())
print(" ", magazine.describe())
print(" ", dvd.describe())
print()

# 1. Borrowing with error handling
print("--- 1. Borrowing ---")
try:
    alice.borrow(book)
    print("Alice borrowed:", book.describe())
    bob.borrow(book)  # should fail: already borrowed
except ValueError as e:
    print("Could not borrow:", e)

try:
    bob.borrow(magazine)
    print("Bob borrowed:", magazine.describe())
    bob.borrow(dvd)  # should fail: borrow limit reached (max_items=1)
except ValueError as e:
    print("Could not borrow:", e)

print("Alice currently has:", alice.borrowed_titles())
print("Bob currently has:", bob.borrowed_titles())
print()

# 2. Returning with error handling
print("--- 2. Returning ---")
try:
    fee = alice.return_item(book, days_late=3)
    print(f"Alice returned '{book.title}'. Late fee: Rs {fee}")
    alice.return_item(dvd)  # should fail: Alice never borrowed the DVD
except ValueError as e:
    print("Could not return:", e)

try:
    fee = bob.return_item(magazine, days_late=0)
    print(f"Bob returned '{magazine.title}'. Late fee: Rs {fee}")
except ValueError as e:
    print("Could not return:", e)

print("Alice currently has:", alice.borrowed_titles())
print("Bob currently has:", bob.borrowed_titles())
print()

# 3. Polymorphism: one loop, no type checks
print("--- 3. Late fees (polymorphism) ---")
items = [book, magazine, dvd]
for item in items:
    print(item.describe(), "-> late fee for 3 days: Rs", item.late_fee(3))
print()

# 4. Class attribute shared by all objects
print("--- 4. Shared class attribute ---")
print("Total items created:", Book.total_items)
print("Same count via LibraryItem:", LibraryItem.total_items)
print()

# 5. Encapsulation
print("--- 5. Encapsulation ---")
try:
    print(book.__available)
except AttributeError as e:
    print("Could not read private attribute:", e)

print("Book available?", book.is_available())
print("Magazine available?", magazine.is_available())
print("DVD available?", dvd.is_available())
print()

# 6. Abstract class cannot be instantiated
print("--- 6. Abstract parent class ---")
try:
    LibraryItem("x", 99)
except TypeError as e:
    print("Could not create LibraryItem:", e)
