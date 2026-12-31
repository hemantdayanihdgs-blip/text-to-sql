# Text-to-SQL: Beginner Project Guide

## What are we building?

Text-to-SQL means converting a question written in ordinary language into a SQL query that a database can execute.

Example:

- Question: Show CSE students whose CGPA is above 8.5.
- SQL: SELECT name FROM students WHERE branch = 'CSE' AND cgpa > 8.5;

The intended system should understand the question, identify relevant database tables and columns, generate SQL, check it for safety, execute it and explain the result. Some of these stages are future goals, not completed features.

## Intended system architecture

```mermaid
flowchart TD
 A[User question] --> B[Understand intent and constraints]
 B --> C[Retrieve relevant schema]
 C --> D[Generate SQL]
 D --> E[Validate safety]
 E -->|Safe| F[Execute read-only query]
 E -->|Unsafe| X[Reject]
 F -->|Error| G[Prepare correction context]
 G --> H[Retry, maximum two times]
 H --> F
 F -->|Success| I[Format result]
 I --> J[Return table, explanation or chart]
```

**Intent** means what the user wants done, such as count, filter, rank or average. **Schema retrieval** means finding the relevant database structure. **SQL generation** means writing a query. **Validation** checks whether a query is allowed. **Read-only execution** means retrieving data without modifying the database. **Retry** means attempting a correction after an execution error, within a fixed limit.

## What the current baseline actually does

The historical retrieval baseline used a JSON file of stored questions and SQL. The current command-line demo now calls `parameterized_retrieval.generate_sql()` directly and executes its parameterized SQL through the read-only SQLite connection. The generator is a deliberately limited rule-based safety baseline, not a trained language model. It rejects unsupported or ambiguous questions rather than claiming to understand arbitrary wording. The stored-question retrieval evaluator remains available for historical comparison, but it is no longer the active demo path.

```mermaid
flowchart TD
 A[User question] --> B[Normalize text]
 B --> C[Compare with stored questions]
 C --> D{Similar match?}
 D -->|Yes| E[Retrieve stored SQL]
 D -->|No| F[No match]
 E --> G[Execute against SQLite]
 G --> H[Display result]
```

This is a **retrieval baseline**, not a trained language model and not a dynamic SQL generator. A **false positive** occurs when it chooses the wrong stored query and returns a plausible but incorrect answer. Unsupported questions should be rejected rather than guessed.

## Database concepts

| Term | Beginner meaning | Project example |
|---|---|---|
| Database | Organized collection of data | college.db |
| Relational database | Data stored in connected tables | College database |
| Table | Rows and columns about one type of thing | students |
| Row / record | One item in a table | One student |
| Column / field | One property | cgpa |
| Primary key (PK) | Unique row identifier | students.student_id |
| Foreign key (FK) | Reference to another table's key | enrollments.student_id |
| Schema | Tables, columns, types and relationships | Used to construct valid SQL |
| NULL | Missing or unknown value | Missing joined course |
| JOIN | Combines related rows | Students with enrollments |
| Query | Instruction sent to the database | SELECT statement |
| Result set | Rows returned by a query | Answer table |

### Database relationship diagram

```mermaid
erDiagram
 STUDENTS ||--o{ ENROLLMENTS : has
 COURSES ||--o{ ENROLLMENTS : includes
 FACULTY ||--o{ COURSES : teaches
```

The project tables are students(student_id, name, branch, year, cgpa), faculty(faculty_id, name, department, experience), courses(course_id, course_name, credits, faculty_id) and enrollments(enrollment_id, student_id, course_id, semester, grade). An enrollment connects a student to a course.

## Python and Git vocabulary

| Term | Meaning |
|---|---|
| Python script | A saved file ending in .py |
| Variable | Named storage for a value |
| Data type | Kind of value, such as integer, string or Boolean |
| Function | Reusable block of instructions |
| Module | Python file that can be imported |
| Library | Reusable code package |
| Virtual environment | Isolated Python package environment |
| Git | Version-control system that records changes |
| GitHub | Hosted Git repository platform |
| Commit | Saved snapshot of tracked changes |
| Branch | Separate line of development |
| Fetch | Download remote history without integrating it |
| Pull | Fetch and integrate remote changes |
| README | Project guide and instructions |
| Test | Code that checks expected behaviour |
| Regression | Previously working behaviour breaks after a change |

### Git workflow

```mermaid
flowchart LR
 A[Edit files] --> B[git status]
 B --> C[git add]
 C --> D[git commit]
 D --> E[git push]
 E --> F[GitHub]
 F --> G[git fetch]
 G --> H[Review and pull or merge]
```

Check git status before syncing. Do not use force-push or destructive reset commands to resolve unexplained branch differences.

## Evaluation terms

| Metric | What it tells us |
|---|---|
| Execution success | Did SQL run without an execution error? |
| Result equivalence | Did candidate SQL return the same results as trusted reference SQL? |
| Retrieval accuracy | Did the baseline retrieve the intended stored example? |
| Unsupported rejection | Did the system reject questions it cannot answer? |
| Latency | How long did processing take? |

Execution success is not semantic correctness. Valid SQL can still use the wrong filter, join or aggregation.

```mermaid
flowchart TD
 A[Question] --> B[Trusted reference SQL]
 A --> C[Candidate SQL]
 B --> D[Reference result]
 C --> E[Candidate result]
 D --> F[Compare rows and duplicates]
 E --> F
 F --> G[Equivalent or different]
```

The repository's score.py compares query results. It preserves duplicate rows and ignores row order by default; order-sensitive comparison can be enabled. It is not a complete semantic judge and depends on reviewed reference SQL.

## Safety terms

- **Read-only connection:** opens a database without normal write access.
- **SQLite authorizer:** callback that can allow or deny database operations.
- **Allowlist:** explicit list of permitted operations.
- **SQL injection:** untrusted input changes a SQL statement's meaning.
- **Least privilege:** grant only the permissions a component needs.
- **Resource limit:** cap time or work to prevent runaway queries.

db.py uses a read-only SQLite URI and an authorizer. This is useful layered protection, not a complete production security guarantee. Later hardening must consider query timeouts, resource limits, permitted functions and tables, and safe error handling.

## Repository map

    text-to-sql/
    ├── week1/                  # Python, Git, SQL and SQLite foundations
    ├── week2/                  # Advanced SQL and evaluation
    ├── week3/                  # PyTorch and neural-network foundations
    ├── week4/                  # NLP, embeddings, attention and Transformers
    ├── data/                   # Natural-language / SQL dataset
    ├── database/               # SQLite database
    ├── tests/                  # Automated checks
    ├── db.py                   # Shared read-only database connection
    ├── day7_demo.py            # Retrieval baseline demonstration
    ├── evaluate_dataset.py     # SQL execution evaluation
    ├── validate_dataset.py     # Dataset validation
    ├── score.py                # SQL result comparison
    ├── failure_log.md          # Engineering failures and fixes
    └── results.md              # Evaluation history

## Weekly learning guides

- [Week 3: PyTorch and neural networks](week3/README.md)
- [Week 4: NLP foundations and Transformer architecture](week4/README.md)
- [Week 4 experiment tracking](week4/results.md)

## Run and test the current project

Run from the repository root in the activated project environment.

    python create_database.py
    python day7_demo.py
    python validate_dataset.py
    python evaluate_dataset.py
    python tests/baseline_robustness.py
    python -m unittest discover -s tests -p "test_*.py" -v

Week 3 requires PyTorch:

    python week3/week3_day6_test.py
    python week3/day7_experiments.py

Week 4 requires PyTorch:

    python week4/week4_day7_practical_nlp.py

A script running without an exception does not prove its logic is correct. Inspect output and run tests.

## Roadmap

| Week | Focus | Status |
|---|---|---|
| 1 | Python, Git, SQL basics and SQLite | Completed |
| 2 | Joins, subqueries, CTEs, window functions and evaluation | Completed |
| 3 | PyTorch tensors, autograd, neural networks and training | Learning sequence completed; corrected experiments recorded |
| 4 | NLP, tokens, embeddings, attention and Transformers | Learning sequence completed; practical mini-project added |
| 5 | Prompting, evaluation and Spider dataset | Upcoming |
| 6 | Fine-tuning and LoRA | Upcoming |
| 7 | Training experiments and model comparison | Upcoming |
| 8 | Embeddings and schema retrieval | Upcoming |
| 9 | Safe SQL execution and self-correction | Upcoming |
| 10 | Error analysis and ablation experiments | Upcoming |
| 11 | FastAPI, Streamlit and Docker | Upcoming |
| 12 | Report, demo and presentation | Upcoming |

Only completed work and measured results should be marked completed. Future topics are plans, not implemented features.
