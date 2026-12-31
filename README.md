# D-Arcues: Text-to-SQL Learning Project

A learning-focused project exploring how natural-language questions can be converted into safe, executable SQL. The repository currently contains the completed Weeks 1–4 learning work and a conservative, rule-based SQL baseline. It does **not** yet contain a trained Text-to-SQL language model.

## Current project status

**Stage:** End of Week 4, ready to begin Week 5.

| Area | Current status |
|---|---|
| Python, Git, SQL and SQLite foundations | Completed |
| Advanced SQL, joins, CTEs and window functions | Completed |
| PyTorch and neural-network foundations | Completed |
| NLP, tokenization, embeddings, attention and Transformers | Completed as learning exercises |
| Database setup and deterministic rebuild | Fixed and checked in CI |
| Parameterized SQL baseline | Implemented for a small, explicit set of question patterns |
| Read-only database access | Implemented through SQLite read-only connection and authorizer |
| Automated regression tests | Present; full unittest discovery passed in PR #2 CI |
| Pretrained-model Text-to-SQL generation | Not started |
| Spider benchmark evaluation | Not started |
| Fine-tuning, LoRA and schema retrieval | Not started |
| Streamlit application | Not started |

The current baseline deliberately rejects unsupported, ambiguous and compound questions. This is safer than silently dropping conditions, but it also means coverage is narrow.

## What works today

The active command-line demo calls `parameterized_retrieval.generate_sql()`. The generator uses strict complete-question patterns and SQL parameters rather than inserting user values directly into SQL strings.

Currently supported categories include:
- Student CGPA comparisons and CGPA ranges.
- Course-credit comparisons.
- Top and bottom student rankings by CGPA.
- Student filtering for CSE, ECE or IT.
- Branch-specific and overall average CGPA.
- Student counts, counts by branch and listing all students.

The exact accepted wording is intentionally restrictive. For example, compound requests such as “Show IT students with CGPA above 8.5” are rejected rather than partially answered. This is a known coverage limitation, not a successful interpretation.

## Current architecture

```mermaid
flowchart TD
 A[User question] --> B[Normalize and check blocked terms]
 B --> C{Exact supported pattern?}
 C -->|No| X[Reject]
 C -->|Yes| D[Build parameterized SELECT]
 D --> E[Read-only SQLite connection]
 E --> F[Return result rows]
```

This is a **rule-based parameterized SQL baseline**, not a fuzzy retrieval system in the active demo path and not a trained language model. The older dataset retrieval evaluator remains in the repository for historical comparison.

## Database

The database is SQLite at `database/college.db`. The deterministic creation script builds these tables:

| Table | Expected records after rebuild |
|---|---:|
| students | 11 |
| faculty | 4 |
| courses | 7 |
| enrollments | 15 |

Relationships:
- A student can have multiple enrollments.
- A course can have multiple enrollments.
- A faculty member can teach multiple courses.

To rebuild the local database:

```powershell
python create_database.py
```

The GitHub Actions workflow removes the database before rebuilding it, then checks these expected table counts. This tests the fresh-database path rather than relying on a previously existing database.

## Evaluation and evidence

Do not confuse these metrics:

- **SQL execution success:** the query ran.
- **Result equivalence:** candidate SQL returned the same result as trusted reference SQL.
- **Supported-question coverage:** the system answered supported questions.
- **Unsupported rejection:** the system refused requests outside its capability.
- **Safety:** unsafe requests did not result in database modification or disclosure.

The repository has historical fuzzy-retrieval results, synthetic stress diagnostics, unit tests and a recent small simulation. These are different test types and must not be combined into one headline accuracy score. See [results.md](results.md) and [failure_log.md](failure_log.md) for scope and caveats.

The latest 24-question simulation exercised the strict generator against a temporary in-memory SQLite fixture, not the committed `database/college.db`. It reported 12 supported questions answered, 12 unsupported questions rejected and zero SQL execution errors. This is a useful smoke test, not a representative benchmark.

## Safety boundary

The demo uses a read-only SQLite connection and an authorizer. The generator only emits SELECT statements for its supported patterns and uses parameterized values. This is a useful safety baseline, not a production security guarantee. Production hardening still needs explicit resource limits, query timeouts, broader schema/permission review, safe error handling and adversarial testing.

## Repository structure

```text
text-to-sql/
├── week1/                  # Python, Git, SQL and SQLite
├── week2/                  # Advanced SQL and relational querying
├── week3/                  # PyTorch and neural-network foundations
├── week4/                  # NLP and Transformer foundations
├── data/                   # Natural-language / SQL examples
├── database/               # SQLite database
├── tests/                  # Unit, robustness and stress tests
├── create_database.py      # Deterministic database setup
├── parameterized_retrieval.py
├── day7_demo.py            # Current rule-based baseline demo
├── db.py                   # Read-only database connection
├── score.py                # SQL result-equivalence scorer
├── failure_log.md          # Failures, fixes and known limitations
└── results.md              # Evaluation history and caveats
```

## Setup and run

From the repository root, with the project environment activated:

```powershell
pip install -r requirements.txt
python create_database.py
python day7_demo.py
```

Useful validation commands:

```powershell
python validate_dataset.py
python evaluate_dataset.py
python tests/baseline_robustness.py
python -m unittest discover -s tests -p "test_*.py" -v
```

Week 3 and Week 4 exercises use PyTorch. See their weekly READMEs for the individual lesson commands.

## Learning roadmap

| Week | Focus | Status |
|---|---|---|
| 1 | Python, Git, SQL basics and SQLite | Completed |
| 2 | Joins, subqueries, CTEs, window functions and evaluation | Completed |
| 3 | PyTorch tensors, autograd, neural networks and training | Learning sequence completed |
| 4 | NLP, tokens, embeddings, attention and Transformers | Learning sequence completed |
| 5 | Pretrained models, prompting, Spider and evaluation | Next |
| 6 | Fine-tuning and LoRA | Planned |
| 7 | Training experiments and model comparison | Planned |
| 8 | Embeddings and schema retrieval | Planned |
| 9 | Safe SQL execution and self-correction | Planned |
| 10 | Error analysis and ablation experiments | Planned |
| 11 | FastAPI, Streamlit and Docker | Planned |
| 12 | Report, demo and presentation | Planned |

## Next milestone: Week 5

The next meaningful step is to evaluate an untouched pretrained model on a defined Text-to-SQL benchmark, beginning with a small, reproducible Spider subset. Record the model, prompt, schema context, dataset split, exact-match score, execution accuracy, failures and runtime before tuning. Keep the current strict generator as a conservative baseline for comparison.

## Weekly learning guides

- [Week 3: PyTorch and neural networks](week3/README.md)
- [Week 4: NLP foundations and Transformer architecture](week4/README.md)
- [Week 4 experiment notes](week4/results.md)
