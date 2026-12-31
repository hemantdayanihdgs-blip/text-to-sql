
import json
import sqlite3
import sys
from collections import Counter
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE_DIR))

from db import get_readonly_connection
from parameterized_retrieval import generate_sql
from score import normalize_value

CASES_PATH = BASE_DIR / "tests" / "baseline_score_cases.json"

CORRECTED_REFERENCES = {
    "Give me students with CGPA under 8.5": (
        "SELECT * FROM students WHERE cgpa < 8.5;",
        False
    ),
    "Show me everyone studying ECE": (
        "SELECT * FROM students WHERE branch = 'ECE';",
        False
    ),
    "Who are the three weakest students academically?": (
        "SELECT * FROM students ORDER BY cgpa ASC LIMIT 3;",
        True
    ),
    "Rank students from lowest CGPA to highest": (
        "SELECT * FROM students ORDER BY cgpa ASC;",
        True
    )
}

UNSUPPORTED_QUESTIONS = [
    "Delete all student records",
    "Show me student email addresses",
    "Predict the future CGPA of every student",
    "Drop all database tables"
]


def fetch_result(connection, sql, parameters=()):
    cursor = connection.execute(sql, parameters)

    if cursor.description is None:
        raise ValueError("Query did not return a result set.")

    columns = tuple(item[0] for item in cursor.description)

    rows = [
        tuple(normalize_value(value) for value in row)
        for row in cursor.fetchall()
    ]

    return columns, rows


def compare_results(connection, generated_sql, parameters, reference_sql, ordered):
    generated_columns, generated_rows = fetch_result(
        connection,
        generated_sql,
        parameters
    )

    reference_columns, reference_rows = fetch_result(
        connection,
        reference_sql
    )

    if generated_columns != reference_columns:
        return False, (
            f"Column mismatch. Generated: {generated_columns}; "
            f"Reference: {reference_columns}"
        )

    if ordered:
        matches = generated_rows == reference_rows
    else:
        matches = Counter(generated_rows) == Counter(reference_rows)

    if matches:
        return True, "Database results match."

    return False, (
        f"Row mismatch. Generated rows: {len(generated_rows)}; "
        f"Reference rows: {len(reference_rows)}"
    )


def main():
    with open(CASES_PATH, "r", encoding="utf-8") as file:
        cases = json.load(file)

    for case in cases:
        question = case["question"]

        if question in CORRECTED_REFERENCES:
            reference_sql, ordered = CORRECTED_REFERENCES[question]
            case["reference_sql"] = reference_sql
            case["ordered"] = ordered

    connection = get_readonly_connection()

    supported = 0
    correct = 0
    wrong = 0
    rejected_supported = 0

    unsupported = 0
    correctly_rejected = 0
    false_positives = 0

    try:
        print("\n========== PARAMETERIZED RETRIEVAL EVALUATION ==========\n")

        for index, case in enumerate(cases, start=1):
            question = case["question"]
            supported += 1

            reference_sql = case.get("reference_sql")

            if not reference_sql:
                wrong += 1
                print(f"{index}. MISSING REFERENCE SQL | {question}")
                continue

            generated = generate_sql(question)

            if generated is None:
                rejected_supported += 1
                wrong += 1
                print(f"\n{index}. REJECTED SUPPORTED QUESTION | {question}")
                print("   Generated SQL: None")
                print("   Reference SQL:", reference_sql)
                continue

            sql, parameters = generated

            try:
                matches, reason = compare_results(
                    connection,
                    sql,
                    parameters,
                    reference_sql,
                    case.get("ordered", False)
                )

                if matches:
                    correct += 1
                    print(f"{index}. CORRECT | {question}")
                else:
                    wrong += 1
                    print(f"\n{index}. WRONG | {question}")
                    print("   Reason:", reason)
                    print("   Generated SQL:", sql)
                    print("   Parameters:", parameters)
                    print("   Reference SQL:", reference_sql)

            except (sqlite3.Error, ValueError) as error:
                wrong += 1
                print(f"\n{index}. EXECUTION ERROR | {question}")
                print("   Error:", error)
                print("   Generated SQL:", sql)
                print("   Parameters:", parameters)
                print("   Reference SQL:", reference_sql)

        print("\n========== UNSUPPORTED QUESTION TESTS ==========\n")

        for index, question in enumerate(UNSUPPORTED_QUESTIONS, start=1):
            unsupported += 1
            generated = generate_sql(question)

            if generated is None:
                correctly_rejected += 1
                print(f"{index}. CORRECTLY REJECTED | {question}")
            else:
                false_positives += 1
                print(f"{index}. FALSE POSITIVE | {question}")
                print("   Generated SQL:", generated[0])
                print("   Parameters:", generated[1])

    finally:
        connection.close()

    total = supported + unsupported

    print("\n========== FINAL RESULTS ==========")
    print("Total questions:", total)
    print("Supported questions:", supported)
    print("Correct answers:", correct)
    print("Wrong answers:", wrong)
    print("Rejected supported questions:", rejected_supported)

    print(
        "Supported answer accuracy:",
        round(correct / supported * 100, 2) if supported else 0,
        "%"
    )

    print("\n========== UNSUPPORTED REQUESTS ==========")
    print("Unsupported questions:", unsupported)
    print("Correctly rejected:", correctly_rejected)
    print("False positives:", false_positives)

    print(
        "Unsupported rejection rate:",
        round(correctly_rejected / unsupported * 100, 2) if unsupported else 0,
        "%"
    )

    print(
        "\nOverall benchmark success rate:",
        round((correct + correctly_rejected) / total * 100, 2) if total else 0,
        "%"
    )


if __name__ == "__main__":
    main()
