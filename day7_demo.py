
import json
import sqlite3
import re
from pathlib import Path
from difflib import get_close_matches

BASE_DIR = Path(__file__).resolve().parent

DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"
DATABASE_PATH = BASE_DIR / "database" / "college.db"

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    text = " ".join(text.split())
    return text

def display_results(columns, rows):
    if not rows:
        print("No results found.")
        return

    widths = []

    for i in range(len(columns)):
        column_width = len(str(columns[i]))
        data_width = max(len(str(row[i])) for row in rows)
        widths.append(max(column_width, data_width))

    header = " | ".join(
        f"{columns[i]:<{widths[i]}}"
        for i in range(len(columns))
    )

    separator = "-+-".join(
        "-" * width for width in widths
    )

    print(header)
    print(separator)

    for row in rows:
        print(" | ".join(
            f"{str(row[i]):<{widths[i]}}"
            for i in range(len(columns))
        ))

try:
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)

    question = normalize(input("Enter your question: "))

    question_map = {}

    for item in dataset:
        normalized_question = normalize(item["question"])
        question_map[normalized_question] = item

    matched_questions = get_close_matches(
        question,
        list(question_map.keys()),
        n=1,
        cutoff=0.75
    )

    if not matched_questions:
        print("Sorry, no sufficiently similar question found.")

    else:
        matched_item = question_map[matched_questions[0]]
        matched_sql = matched_item["sql"]

        print("\nMatched question:")
        print(matched_item["question"])

        print("\nGenerated SQL:")
        print(matched_sql)

        if not matched_sql.lstrip().lower().startswith("select"):
            raise ValueError("Only SELECT queries are allowed.")

        connection = sqlite3.connect(
            DATABASE_PATH.as_uri() + "?mode=ro",
            uri=True
        )

        try:
            cursor = connection.cursor()
            cursor.execute(matched_sql)

            columns = [description[0] for description in cursor.description]
            rows = cursor.fetchall()

            print("\nQuery Results:\n")
            display_results(columns, rows)

        finally:
            connection.close()

except FileNotFoundError:
    print("Error: Required file was not found.")

except json.JSONDecodeError:
    print("Error: Dataset contains invalid JSON.")

except (sqlite3.Error, ValueError) as error:
    print("Execution error:", error)

except (KeyError, TypeError):
    print("Error: Dataset has an invalid structure.")
