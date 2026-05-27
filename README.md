# Expense Tracker

A lightweight, clean, and interactive Command Line Interface (CLI) application built with Python to help you track your daily expenses. It uses standard text file storage (`expenses.txt`) to persist your transaction history across runs.

## Features

- **Add Expense**: Log new expenses easily. You can press Enter to automatically use today's date, or specify a custom date (`YYYY-MM-DD`). Includes input checks for numeric amounts and category validation.
- **View Expenses**: Display all your logged expenses in a beautifully aligned tabular format.
- **View Expense Summary**: See your total spending alongside a complete category breakdown, showing exact amounts and sorted by percentage.
- **Filter Expenses**: Search and filter your historical expenses case-insensitively by category.
- **Delete Expense**: Safely remove erroneous expense entries by row number.
- **Robust Storage**: Stores entries in `expenses.txt` as clean CSV records, automatically sanitizing user inputs (e.g. replacing commas with spaces) to prevent file corruption.

---

## Getting Started

### Prerequisites

Make sure you have [Python 3](https://www.python.org/downloads/) installed.

### Installation

1. Open your terminal or Command Prompt.
2. Navigate to the project directory:
   ```powershell
   cd "c:\SAGAR\Newfolder\projects for code analyser\Expense Tracker"
   ```

### Running the Application

Launch the interactive console menu by running:
```powershell
python main.py
```

---

## Project Structure

```text
├── main.py        # Core application logic, validation, and CLI menu
├── expenses.txt   # Plain-text local database storing your expenses
└── README.md      # Project documentation
```

---

## Interface Preview

When you launch the application, you'll be greeted with an interactive console menu:

```text
========== Expense Tracker ==========
1. Add Expense
2. View Expenses
3. View Expense Summary
4. Filter Expenses by Category
5. Delete Expense
6. Exit
Enter your choice:
```
Simply choose a number corresponding to the action you want to take and follow the simple terminal prompts!
