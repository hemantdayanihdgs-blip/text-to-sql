# Text-to-SQL

A learning and engineering project exploring how natural-language questions can be mapped to SQL queries and executed against a relational database. Learning materials are organized by week, while the runnable baseline and shared resources remain at the repository root.

## Progress
- Week 1: Python, Git, SQL fundamentals and SQLite completed.
- Week 2: Advanced SQL, dataset validation, execution evaluation and retrieval robustness completed.
- Week 3: PyTorch and neural-network foundations completed locally. The mini-project and reported metrics are documented in `week3/`.
- Weeks 4–12: Upcoming.

## Current baseline
The prototype uses a predefined JSON question-to-SQL dataset. It normalizes user input, searches for a sufficiently similar stored question with Python's `difflib`, retrieves the associated SQL and executes it against SQLite. This is a dataset-retrieval baseline, not yet a semantic language model or dynamic SQL generator.

## Repository structure
```text
text-to-sql/
├── week1/
│   ├── day4_queries.py
│   └── day5_aggregates.py
├── week2/
│   ├── day8_joins.py
│   ├── day9_advanced_joins.py
│   ├── day10_multi_table_joins.py
│   ├── day11_subqueries.py
│   ├── day12_ctes.py
│   └── day13_window_functions.py
├── week3/
│   ├── day7_mini_project.py
│   ├── README.md
│   └── results.md
├── data/text_to_sql_dataset.json
├── database/college.db
├── tests/baseline_robustness.py
├── create_database.py
├── day7_demo.py
├── evaluate_dataset.py
├── validate_dataset.py
├── failure_log.md
└── results.md
```

## Database
The SQLite database contains `students`, `faculty`, `courses` and `enrollments`. Foreign-key relationships connect courses to faculty and enrollments to students and courses.

## Setup
Clone the repository and run commands from its root:

```powershell
git clone https://github.com/hemantdayanihdgs-blip/text-to-sql.git
cd text-to-sql
```

The SQL baseline uses Python's standard library and SQLite. Week 3 requires PyTorch in the active Python environment.

## Run the baseline
```powershell
python day7_demo.py
python validate_dataset.py
python evaluate_dataset.py
python tests/baseline_robustness.py
```

Execution success does not prove semantic correctness. The evaluator checks whether SQL executes against the current schema, not whether its result matches the user's intended meaning.

## Run weekly learning scripts
Week 1:
```powershell
python week1/day4_queries.py
python week1/day5_aggregates.py
```

Week 2:
```powershell
python week2/day8_joins.py
python week2/day9_advanced_joins.py
python week2/day10_multi_table_joins.py
python week2/day11_subqueries.py
python week2/day12_ctes.py
python week2/day13_window_functions.py
```

Week 3:
```powershell
python week3/day7_mini_project.py
```

## Evaluation records
- `failure_log.md`: engineering failures and follow-up actions.
- `results.md`: baseline evaluation history.
- `week3/results.md`: user-reported PyTorch mini-project metrics.

## Roadmap
| Week | Focus | Status |
|---|---|---|
| 1 | Python, Git, SQL and SQLite | Completed |
| 2 | Advanced SQL and evaluation | Completed |
| 3 | PyTorch and neural networks | Completed |
| 4 | NLP, tokens, embeddings, attention and Transformers | Upcoming |
| 5 | Prompting, evaluation and Spider dataset | Upcoming |
| 6 | Fine-tuning and LoRA | Upcoming |
| 7 | Training experiments and model comparison | Upcoming |
| 8 | Embeddings and schema retrieval | Upcoming |
| 9 | Safe SQL execution and self-correction | Upcoming |
| 10 | Error analysis and ablation experiments | Upcoming |
| 11 | FastAPI, Streamlit and Docker | Upcoming |
| 12 | Report, demo and presentation | Upcoming |
