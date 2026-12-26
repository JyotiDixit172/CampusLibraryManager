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
