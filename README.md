# Text-to-SQL

A learning project that explores how natural-language questions can be mapped to SQL queries and executed against a relational database.

## Current approach

The current prototype uses a predefined JSON question-to-SQL dataset. It normalizes the user's input, searches for a sufficiently similar stored question with Python's `difflib`, retrieves the associated SQL, and executes it against SQLite.

This is a dataset-retrieval baseline, not yet a semantic language model or an SQL-generating AI system.

## Technology stack

- Python 3.12
- SQLite
- JSON
- Python standard library: `sqlite3`, `json`, `re`, `pathlib`, `difflib`

No third-party Python packages are required for the current prototype.

## Repository structure

```text
Text-to-SQL/
├── database/
│   └── college.db
├── data/
│   └── text_to_sql_dataset.json
├── create_database.py
├── test_database.py
├── test_json.py
├── day4_queries.py
├── day5_aggregates.py
├── day7_demo.py
├── day8_joins.py
├── day9_advanced_joins.py
├── day10_multi_table_joins.py
├── day11_subqueries.py
├── day12_ctes.py
├── day13_window_functions.py
├── validate_dataset.py
├── evaluate_dataset.py
└── README.md
```

## Database

The SQLite database contains four related tables:

- `students`: student details and CGPA
- `faculty`: faculty details and experience
- `courses`: course details and faculty references
- `enrollments`: student-course registrations, semester and grade

The main relationships are:

- `courses.faculty_id` references `faculty.faculty_id`
- `enrollments.student_id` references `students.student_id`
- `enrollments.course_id` references `courses.course_id`

## Dataset

The dataset is stored in `data/text_to_sql_dataset.json`. Each item contains:

- `id`: unique numeric identifier
- `question`: natural-language question
- `sql`: corresponding SQLite query

The dataset currently contains 70 examples covering:

- Basic SELECT, filtering, sorting and limiting
- Aggregate functions, GROUP BY and HAVING
- INNER, LEFT, RIGHT-equivalent, FULL OUTER and CROSS JOIN concepts
- Multi-table joins and NULL handling
- Subqueries, correlated subqueries, EXISTS and NOT EXISTS
- Common table expressions and recursive CTEs
- Window functions including RANK, DENSE_RANK, ROW_NUMBER, LAG and LEAD
- Mixed and multi-concept queries

## Setup

Install Python 3.12 and clone the repository:

```powershell
git clone https://github.com/hemantdayanihdgs-blip/text-to-sql.git
cd text-to-sql
```

The current project uses only Python's standard library.

If the database needs to be recreated, run:

```powershell
py -3.12 create_database.py
```

## Run the prototype

```powershell
py -3.12 day7_demo.py
```

Enter a natural-language question when prompted. The program attempts to find a sufficiently similar question in the dataset and executes its stored SQL.

## Run the learning scripts

```powershell
py -3.12 day8_joins.py
py -3.12 day9_advanced_joins.py
py -3.12 day10_multi_table_joins.py
py -3.12 day11_subqueries.py
py -3.12 day12_ctes.py
py -3.12 day13_window_functions.py
```

## Validate and evaluate the dataset

Check the dataset structure and SQL syntax:

```powershell
py -3.12 validate_dataset.py
```

Execute the dataset queries in read-only mode and report the execution success rate:

```powershell
py -3.12 evaluate_dataset.py
```

A query can execute successfully and still return zero rows. Execution success checks SQL validity and compatibility with the current schema; it does not prove that the query expresses the intended meaning.

## Current limitations

- The system depends on questions already present in the dataset.
- Fuzzy matching can help with small spelling and formatting differences but does not reliably understand synonyms or substantially different sentence structures.
- SQL is retrieved from stored examples rather than generated dynamically.
- The evaluator checks execution, not semantic correctness or result equivalence.

## Roadmap

| Stage | Focus | Status |
|---|---|---|
| Week 1 | Python, Git, SQL fundamentals and SQLite integration | Completed |
| Week 2 | Joins, subqueries, CTEs, window functions and dataset evaluation | Completed |
| Week 3 | PyTorch, tensors and neural-network foundations | Upcoming |
| Week 4 | NLP foundations, tokens, attention and Transformers | Upcoming |
| Week 5 | Prompting, evaluation and Spider dataset | Upcoming |
| Week 6 | Fine-tuning and LoRA | Upcoming |
| Week 7 | Integration and final Text-to-SQL project | Upcoming |

## Future improvements

- Semantic question embeddings and similarity search
- Model-based SQL generation
- Stronger SQL parsing and validation
- Automated tests for expected query results
- Improved evaluation using execution accuracy and result comparison
- A user-friendly interface

## Evaluation records

- [Failure log](failure_log.md): engineering failures, observed limitations, causes and follow-up actions.
- [Results](results.md): measured evaluation results and experiment history.

Run the baseline retrieval robustness test from the project root:

```powershell
py -3.12 tests/baseline_robustness.py
```

The robustness test measures retrieval of expected dataset entries. It is separate from SQL execution evaluation and does not establish semantic correctness of query results.
