# Text-to-SQL Project

## Overview

This project converts natural-language questions into SQL queries using a predefined question-SQL dataset. It executes the retrieved queries using an SQLite database and displays the results.

## Technologies Used

- Python 3.12
- SQLite
- JSON
- Regular Expressions
- Difflib

## Features

- Natural-language question input
- Dataset-based SQL retrieval
- Case-insensitive question matching
- Text normalization
- Fuzzy matching for minor spelling errors
- SQLite query execution
- Tabular result display
- Basic error handling
- Read-only database connection

## Project Structure

```text
Text-to-SQL/
├── database/
│   └── college.db
├── data/
│   └── text_to_sql_dataset.json
├── create_database.py
├── test_database.py
├── day4_queries.py
├── day5_aggregates.py
├── validate_dataset.py
├── day7_demo.py
└── README.md
```

## Requirements

- Python 3.12
- No external Python packages required for the current demo.

## How to Run

1. Open the project folder in VS Code.
2. Open the terminal.
3. Run the demo:

```powershell
py -3.12 day7_demo.py
```

4. Enter a question when prompted.
5. View the matched SQL query and database results.

## Current Limitations

- Questions must have a sufficiently similar entry in the dataset.
- Fuzzy matching does not understand the meaning of completely different phrasings.
- SQL queries are retrieved from predefined dataset entries rather than generated independently.

## Project Status

Week 1: Basic Text-to-SQL integration completed.

Future improvements include semantic question understanding, dynamic SQL generation, stronger query validation, and a user interface.