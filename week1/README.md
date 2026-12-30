# Week 1: Python, Git, SQL and SQLite Foundations

Week 1 builds the tools needed for the project: Python to write program logic, SQL to ask database questions, SQLite to store data, and Git to track changes.

## 1. Python fundamentals

Python is the programming language used in this project. A script is a saved Python file ending in .py.

- **Variable:** a name that refers to a value.
- **Data type:** describes a value, such as integer, decimal, string or Boolean.
- **List:** ordered collection of values.
- **Dictionary:** collection of key-value pairs.
- **Function:** reusable block of instructions.
- **Module:** a Python file that can be imported.
- **Library:** reusable code package.
- **Virtual environment:** isolated package installation for a project. Activate it in every new terminal session before running scripts that depend on installed packages.

## 2. Git and GitHub

Git records file changes over time. GitHub hosts the remote repository.

```mermaid
flowchart LR
 A[Edit files] --> B[git status]
 B --> C[git add]
 C --> D[git commit]
 D --> E[git push]
 E --> F[GitHub repository]
 F --> G[git fetch]
 G --> H[Review and pull or merge]
```

| Term / command | Meaning |
|---|---|
| Repository | Project tracked by Git |
| Working tree | Files in your local folder |
| Stage / add | Select changes for the next commit |
| Commit | Save a snapshot |
| Push | Send local commits to GitHub |
| Fetch | Download remote history without merging |
| Pull | Fetch and integrate remote changes |
| Branch | Separate line of development |
| Merge | Combine histories |
| Stash | Temporarily store local changes |

Useful commands:

    git status
    git add .
    git commit -m "Describe the change"
    git push
    git fetch origin
    git log --oneline --graph --decorate -8

Always inspect git status before syncing. Avoid force-push and destructive reset commands when branch history is unclear.

## 3. Relational databases

A database stores organized information. A relational database stores information in tables that can be connected through keys.

| Table | Information |
|---|---|
| students | Student identity, branch, year and CGPA |
| faculty | Faculty identity, department and experience |
| courses | Course name, credits and faculty |
| enrollments | Which student takes which course, semester and grade |

A **row** is one record. A **column** is one attribute. A **schema** describes tables, columns, data types and relationships.

### Primary and foreign keys

A **primary key (PK)** uniquely identifies a row, such as students.student_id. A **foreign key (FK)** refers to a key in another table, such as enrollments.student_id.

```mermaid
erDiagram
 STUDENTS ||--o{ ENROLLMENTS : has
 COURSES ||--o{ ENROLLMENTS : includes
 FACULTY ||--o{ COURSES : teaches
```

The many side means one student can have multiple enrollment rows, one course can appear in multiple enrollment rows, and one faculty member can teach multiple courses.

## 4. SQL basics

SQL is the language used to ask a relational database questions.

| Keyword | Meaning |
|---|---|
| SELECT | Choose columns |
| FROM | Choose the table |
| WHERE | Filter individual rows |
| ORDER BY | Sort returned rows |
| LIMIT | Restrict number of returned rows |
| DISTINCT | Remove duplicate result rows |

Example:

    SELECT name, cgpa
    FROM students
    WHERE branch = 'CSE' AND cgpa > 8.5
    ORDER BY cgpa DESC
    LIMIT 5;

Read it step by step: select name and CGPA from students, keep CSE students above 8.5, sort highest CGPA first and return at most five rows.

```mermaid
flowchart TD
 A[students table] --> B[WHERE filters rows]
 B --> C[SELECT chooses columns]
 C --> D[ORDER BY sorts]
 D --> E[LIMIT keeps first N rows]
 E --> F[Result set]
```

## 5. Aggregation

An aggregate function calculates a summary from multiple rows.

| Function | Meaning |
|---|---|
| COUNT | Count rows or non-NULL values |
| SUM | Add numeric values |
| AVG | Calculate average |
| MIN | Smallest value |
| MAX | Largest value |

GROUP BY creates groups with the same grouping value. HAVING filters groups after aggregation.

    SELECT branch, AVG(cgpa) AS average_cgpa
    FROM students
    GROUP BY branch
    HAVING AVG(cgpa) > 8.0;

```mermaid
flowchart TD
 A[Student rows] --> B[Group by branch]
 B --> C[Calculate average CGPA]
 C --> D[HAVING filters groups]
 D --> E[Branch averages]
```

WHERE filters individual rows before grouping. HAVING filters groups after aggregation.

## 6. SQLite and Python

SQLite is a relational database engine that stores data in a file. Python's built-in sqlite3 module connects to the file, executes SQL and fetches results.

```mermaid
flowchart LR
 A[Python script] --> B[sqlite3 connection]
 B --> C[SQLite database file]
 C --> D[SQL query]
 D --> E[Rows returned to Python]
```

The project database is database/college.db. The shared db.py later provides a read-only connection for safer query execution.

## 7. How Week 1 supports Text-to-SQL

The future system needs Python to process questions and call libraries, SQL to query the data, and the schema to identify valid tables and columns. Git preserves development history so changes and fixes can be tracked.

## 8. Run Week 1 scripts

Run from the repository root:

    python week1/day4_queries.py
    python week1/day5_aggregates.py
    python create_database.py
    python test_database.py
    python test_json.py

Read a script before running it against a database with data you need to preserve. A database-creation script may insert or recreate records.

## 9. Revision checklist

- [ ] Explain table, row and column.
- [ ] Identify primary and foreign keys.
- [ ] Write SELECT with WHERE, ORDER BY and LIMIT.
- [ ] Explain COUNT, SUM, AVG, MIN and MAX.
- [ ] Explain GROUP BY versus HAVING.
- [ ] Describe how Python connects to SQLite.
- [ ] Explain add, commit, push, fetch and pull.
