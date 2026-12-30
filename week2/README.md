# Week 2: Advanced SQL and Query Evaluation

Week 2 teaches SQL for questions involving related tables, nested logic, reusable query steps and rankings. It also introduces dataset validation and evaluation.

## 1. JOINs: combine related tables

A JOIN combines rows from tables using a relationship, usually primary-key and foreign-key values. Students and enrollments are linked by student_id.

```mermaid
flowchart LR
 A[students] -->|student_id| C[JOIN]
 B[enrollments] -->|student_id| C
 C --> D[Student and enrollment rows]
```

| JOIN | Meaning |
|---|---|
| INNER JOIN | Keep rows with a match on both sides |
| LEFT JOIN | Keep every left-side row; unmatched right columns become NULL |
| RIGHT JOIN | Keep every right-side row; unmatched left columns become NULL |
| FULL OUTER JOIN | Keep matched and unmatched rows from both sides |
| CROSS JOIN | Pair every left row with every right row |

SQLite supports INNER, LEFT and CROSS JOIN. RIGHT and FULL OUTER JOIN support depends on SQLite version.

### INNER versus LEFT

```mermaid
flowchart TD
 A[Students as left table] --> B[Find matching enrollments]
 B --> C{Matching enrollment?}
 C -->|INNER JOIN| D[Return matched students only]
 C -->|LEFT JOIN| E[Return all students]
 E --> F[Unmatched enrollment columns are NULL]
```

Use INNER JOIN when the question asks for students who have enrollments. Use LEFT JOIN when it asks for every student, including those without enrollments.

**NULL** means missing or unknown, not zero or an empty string. Use IS NULL rather than = NULL. COALESCE(value, replacement) returns a replacement when value is NULL.

## 2. Multi-table joins and fan-out

A multi-table join connects three or more tables. Student names and course names require students → enrollments → courses.

```mermaid
flowchart LR
 A[students] --> B[enrollments]
 C[courses] --> B
 B --> D[Student-course pairs]
```

**Fan-out** happens when one row matches multiple rows in another table. A student with three enrollments becomes three joined rows. This is correct for enrollment-level questions but can inflate counts or averages if you intended to count unique students.

- COUNT(*) counts joined rows.
- COUNT(column) counts non-NULL values.
- COUNT(DISTINCT column) counts unique non-NULL values.

DISTINCT should be used only when removing duplicates matches the question's meaning, not to hide an incorrect join.

## 3. Subqueries

A subquery is a query inside another query. It can calculate a value or produce rows used by the outer query.

    SELECT name, cgpa
    FROM students
    WHERE cgpa > (SELECT AVG(cgpa) FROM students);

The inner query calculates the average. The outer query compares each student against it.

- IN checks whether a value belongs to a returned set.
- EXISTS checks whether at least one matching row exists.
- NOT EXISTS checks that no matching row exists.
- A correlated subquery refers to a value from the current outer row.

```mermaid
flowchart TD
 A[Outer query checks a student] --> B[Run related inner query]
 B --> C{Does a matching row exist?}
 C -->|EXISTS| D[Keep row]
 C -->|NOT EXISTS| E[Keep row only if no match]
```

**Vacuous truth:** a condition such as "there is no course the student failed" can be true when the student has no courses. If the question requires at least one course, add an explicit existence condition.

## 4. Common Table Expressions (CTEs)

A CTE is a named temporary result defined with WITH. It exists for one SQL statement and can make a complex query easier to read.

    WITH branch_averages AS (
        SELECT branch, AVG(cgpa) AS average_cgpa
        FROM students
        GROUP BY branch
    )
    SELECT branch, average_cgpa
    FROM branch_averages
    WHERE average_cgpa > 8.0;

```mermaid
flowchart TD
 A[WITH branch_averages] --> B[Group students by branch]
 B --> C[Calculate average CGPA]
 C --> D[Outer SELECT reads named result]
 D --> E[Filter and display branches]
```

A recursive CTE refers to itself. It generally has an anchor query that supplies starting rows and a recursive query that produces further rows. It is useful for hierarchies and sequences.

## 5. Window functions

A window function calculates a value using related rows while keeping each input row in the result. Unlike GROUP BY, it does not collapse all rows into one row per group.

- OVER defines the window.
- PARTITION BY divides rows into groups.
- ORDER BY defines order within a group.
- ROW_NUMBER assigns a unique sequential number.
- RANK assigns ranks with gaps after ties.
- DENSE_RANK assigns ranks without gaps after ties.
- LAG reads a previous row's value.
- LEAD reads a following row's value.
- SUM(...) OVER can calculate running or windowed totals.

```mermaid
flowchart TD
 A[Input rows] --> B[PARTITION BY branch]
 B --> C[ORDER BY CGPA descending]
 C --> D[Apply ROW_NUMBER or RANK]
 D --> E[Keep original rows plus rank]
```

Example:

    SELECT name, branch, cgpa,
           RANK() OVER (PARTITION BY branch ORDER BY cgpa DESC) AS branch_rank
    FROM students;

A window frame defines which rows around the current row contribute to a calculation. For running totals, an explicit frame can avoid ambiguity.

## 6. Dataset and evaluation vocabulary

The JSON dataset stores natural-language questions with reference SQL.

| Term | Meaning |
|---|---|
| Dataset | Collection of examples |
| Reference SQL / ground truth | Reviewed SQL intended to represent a question |
| Validation | Checking dataset structure and SQL |
| Execution success | SQL runs without a database error |
| Semantic correctness | Results match what the question asks |
| Retrieval accuracy | Baseline retrieves the intended stored example |
| Unsupported question | Not represented or not safely answerable |
| False positive | System answers despite a wrong or unsupported match |
| False negative | System rejects or misses a question it could answer |

A query can execute successfully and still use the wrong filter, join or aggregation.

```mermaid
flowchart TD
 A[Question and reference SQL] --> B[Candidate SQL]
 B --> C{Does candidate execute?}
 C -->|No| D[Execution failure]
 C -->|Yes| E[Compare candidate and reference results]
 E --> F{Equivalent results?}
 F -->|Yes| G[Result-equivalent]
 F -->|No| H[Semantic mismatch]
```

evaluate_dataset.py primarily checks execution. score.py compares candidate results with trusted reference-query results. Result comparison depends on the reference SQL being correct.

## 7. Read-only execution and safety

db.py opens SQLite with a read-only URI and installs an authorizer callback.

- Read-only URI asks SQLite to open the database without write access.
- Authorizer is a callback SQLite consults before operations.
- Allowlist is an explicit list of permitted action types.
- Least privilege means a component receives only the capabilities it needs.

```mermaid
flowchart TD
 A[Candidate SQL] --> B[Read-only connection]
 B --> C[SQLite authorizer]
 C --> D{Operation permitted?}
 D -->|Yes| E[Execute]
 D -->|No| F[Reject]
 E --> G[Return rows]
```

This is layered protection, not a complete security system. Production hardening should also limit query time and resources, review allowed functions and tables, and avoid exposing sensitive database errors.

## 8. Run Week 2 scripts

Run from the repository root:

    python week2/day8_joins.py
    python week2/day9_advanced_joins.py
    python week2/day10_multi_table_joins.py
    python week2/day11_subqueries.py
    python week2/day12_ctes.py
    python week2/day13_window_functions.py
    python validate_dataset.py
    python evaluate_dataset.py
    python tests/baseline_robustness.py
    python -m unittest discover -s tests -p "test_*.py" -v

## 9. Revision checklist

- [ ] Explain INNER JOIN versus LEFT JOIN.
- [ ] Explain why NULL needs IS NULL.
- [ ] Explain fan-out and COUNT(DISTINCT).
- [ ] Write a subquery using IN or EXISTS.
- [ ] Explain correlated subqueries and vacuous truth.
- [ ] Explain CTEs and recursive CTEs.
- [ ] Explain GROUP BY versus window functions.
- [ ] Distinguish execution success from result correctness.
- [ ] Explain how read-only connections and authorizers protect the database.
