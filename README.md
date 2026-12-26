# Library Management System

A C++ console application for managing a library's books and users, built around three modules: book management, user interaction, and borrowing tracking.

## Features

- Add, search, and display books by ID or title
- Register and display users
- Borrow and return books, linked to the specific user who borrowed them
- Prevents borrowing a book that is already unavailable
- Prevents duplicate book IDs or titles

## Data Structures Used

| Requirement | Structure | Reason |
|---|---|---|
| Store books ordered by ID | `map<int, Book>` | Red-Black tree — keeps books sorted by ID with O(log n) operations |
| Look up a book by title | `unordered_map<string, int>` | Hash table — average O(1) lookup, no ordering needed |
| Look up a user by ID | `unordered_map<int, User>` | Hash table — average O(1) lookup |
| Track who borrowed which book | `map<int, int>` | Maps book ID to the borrowing user's ID |

## OOP Principles

- **Encapsulation** — `LibrarySystem`'s internal containers are private; everything goes through its public methods
- **Separation of concerns** — `Book`, `User`, and `LibrarySystem` each live in their own header/source pair

## Project Structure

```
LibraryManagementSystem/
├── Book.h / Book.cpp
├── User.h / User.cpp
├── LibrarySystem.h / LibrarySystem.cpp
├── main.cpp
└── CMakeLists.txt
```

## Build & Run

```bash
mkdir build && cd build
cmake ..
make
./LibraryManagementSystem
```

Or open the project directly in CLion and press Run.

## Menu Options

1. Display all books
2. Add a book
3. Search for a book by ID
4. Search for a book by title
5. Add a user
6. Display all users
7. Borrow a book by ID
8. Borrow a book by title
9. Return a book by ID
10. Return a book by title
11. Exit

## Possible Extensions

- Persist data to a file instead of in-memory storage
- Add due dates and overdue fine calculation
- Add book categories with subclassing (e.g. `EBook`, `PrintedBook`)
