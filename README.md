# Campus Library Manager

A small Python program for a campus library that lends **books**, **magazines**, and **DVDs**. Staff can store items, let members borrow and return them, and see clear error messages when an action is not allowed.

The project is a practice exercise in object-oriented Python: inheritance, abstract classes, polymorphism, encapsulation, and exception handling. It uses only the Python standard library.

## Features

- Each item type is its own class (`Book`, `Magazine`, `DVD`) and shares common behaviour through the parent class `LibraryItem`.
- Late fees differ by type: books Rs 2/day, magazines Rs 1/day, DVDs Rs 5/day.
- An item's availability and a member's borrowed list are private and change only through methods.
- Invalid actions raise `ValueError` with a readable message:
  - borrowing an item that is already out
  - borrowing past a member's limit (default 3 items)
  - returning an item the member did not borrow
- `main.py` runs a short demo of every feature and prints the results.

## Project structure

```
Campus Library Manager/
├── models.py      # LibraryItem, Book, Magazine, DVD, Member
├── main.py        # demo of borrowing, returning, fees, and errors
├── output.txt     # console output from a full run
├── README.md
└── .gitignore
```

## Requirements

- Python 3.12 or later
- No external packages

## How to run

```bash
python3 main.py
```

On Windows:

```bash
python main.py
```

To save the console output again:

```bash
python3 main.py > output.txt
```

## How the classes fit together

```
LibraryItem (abstract)
├── Book       late fee Rs 2/day, extra field: author
├── Magazine   late fee Rs 1/day, extra field: issue_number
└── DVD        late fee Rs 5/day, extra field: duration_minutes

Member
└── borrows and returns LibraryItem objects
```

`LibraryItem` stores the title, id, and private availability flag. Child classes call `super().__init__(title, item_id)` and implement `late_fee()` with their own daily rate. `Member.borrow()` and `Member.return_item()` update both the member's list and the item's availability.

## Reflection

### Why is `LibraryItem` abstract, and what happens if `DVD` forgets to write `late_fee()`?

`LibraryItem` is abstract because a generic library item has no single late-fee rule; books, magazines, and DVDs each charge a different daily rate. Marking `late_fee()` with `@abstractmethod` forces every child class to supply that method. If `DVD` forgot to implement `late_fee()`, Python would refuse to create a `DVD` object and raise a `TypeError`.

### What happens when you read `item.__available` from outside the class, and why do we use `is_available()` instead?

Reading `item.__available` from outside the class raises an `AttributeError` because Python name-mangling hides attributes that start with `__`. The real stored name is `_LibraryItem__available`, so outside code cannot reach the flag by the original name. `is_available()` is the public method that returns the current value without letting callers change it directly.

### What is the difference between `LibraryItem.total_items` and `self.title`?

`LibraryItem.total_items` is a class attribute: one shared counter that increases whenever any `LibraryItem` (or child) object is created. `self.title` is an instance attribute: each book, magazine, or DVD has its own title stored on that object. Changing one item's title does not affect other items, but every item sees the same `total_items` count.
