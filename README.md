# Library Management System

A desktop-based **Library Management System** built with **Python and
Tkinter**. It provides a simple graphical interface for managing books,
tracking issued books, recording returns, and identifying overdue items.

## Features

### Dashboard

-   View total book titles and total copies in the library.
-   See the number of currently issued and available books.
-   Monitor overdue books.
-   View recently issued books.

### Book Management

-   Add new books with title, author, genre, ISBN, and quantity.
-   Edit existing book details.
-   Delete books, with a check to prevent deleting books that have
    active issues.
-   Search books by title, author, or genre.
-   Track total quantity and currently available copies.

### Issue and Return

-   Issue an available book to a library member.
-   Enter the member's name and lending period in days.
-   Automatically calculate the issue date and due date.
-   Return an issued book and update its availability.
-   View currently active issues and their status.

### Overdue Tracking

-   Automatically identify books whose due dates have passed and that
    have not been returned.
-   Display the member, issue date, due date, and number of days
    overdue.

## Built With

-   **Python 3**
-   **Tkinter** --- graphical user interface
-   **ttk** --- themed tables and widgets
-   **JSON** --- local data storage
-   Python standard-library modules: `os`, `json`, `datetime`, and
    `uuid`

No third-party Python packages are required.

## Requirements

-   Python 3.x
-   Tkinter (usually included with standard Python installations; some
    Linux distributions package it separately)

## Getting Started

### 1. Clone the repository

``` bash
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>
```

Replace the repository URL and folder name with your own GitHub
repository details.

### 2. Run the application

Make sure `library_app.py` is in the current directory, then run:

``` bash
python library_app.py
```

On some systems, use:

``` bash
python3 library_app.py
```

The Library Management System window should open.

## Data Storage

The application automatically stores its records in a file named
`library_data.json` in the same directory as `library_app.py`.

-   The file is created when data is first saved.
-   Book details and issue/return records are stored locally in JSON
    format.
-   Keep `library_data.json` if you want to preserve your library
    records.
-   Back up this file regularly to avoid losing data.

If the JSON file is missing, the application starts with an empty
library.

## Project Structure

``` text
library-management-system/
│
├── library_app.py       # Main Tkinter application
├── library_data.json    # Local data file (created by the app)
└── README.md            # Project documentation
```

`library_data.json` is generated at runtime, so it may not exist in a
fresh clone.

## How to Use

1.  Open the application.
2.  Use the sidebar to navigate between **Dashboard**, **Manage Books**,
    **Issue / Return**, and **Overdue Books**.
3.  Add books from the **Manage Books** page.
4.  Select an available book, enter the member's name and lending
    period, and issue it from **Issue / Return**.
5.  Select an active issue and use **Return Selected Book** when the
    book is returned.
6.  Check **Overdue Books** to see active loans past their due date.

## Notes

-   A book can only be issued when at least one copy is available.
-   The lending period must be a positive whole number of days.
-   A book with active issues cannot be deleted until those books are
    returned.
-   This is a local desktop application; it does not currently provide
    online access, multi-user synchronization, or a database server.

## Contributing

Contributions and suggestions are welcome. You can fork the repository,
create a feature branch, make your changes, and submit a pull request.

## License

No license has been specified yet. Add a `LICENSE` file if you intend to
distribute this project under an open-source license.
