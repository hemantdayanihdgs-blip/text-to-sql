import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"
DATABASE_PATH = BASE_DIR / "database" / "college.db"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

connection = sqlite3.connect(DATABASE_PATH.as_uri() + "?mode=ro", uri=True)
cursor = connection.cursor()

print("TEXT-TO-SQL DATASET VALIDATION")
print("=" * 45)
print("Total examples:", len(dataset))

ids = set()
questions = set()
valid_queries = 0
invalid_entries = 0

for item in dataset:
    if not isinstance(item, dict):
        print("Invalid dataset entry:", item)
        invalid_entries += 1
        continue

    question = item.get("question")
    sql = item.get("sql")
    example_id = item.get("id")

    if not isinstance(example_id, int) or not isinstance(question, str) or not question.strip() or not isinstance(sql, str) or not sql.strip():
        print("Invalid dataset entry:", item)
        invalid_entries += 1
        continue

    if example_id in ids:
        print("Duplicate ID:", example_id)
        invalid_entries += 1
        continue

    normalized_question = " ".join(question.lower().split())

    if normalized_question in questions:
        print("Duplicate question:", question)
        invalid_entries += 1
        continue

    ids.add(example_id)
    questions.add(normalized_question)

    try:
        cursor.execute("EXPLAIN " + sql)
        valid_queries += 1
        print("Example", example_id, ": VALID")

    except sqlite3.Error as error:
        print("Example", example_id, ": INVALID")
        print("Error:", error)

print("=" * 45)
print("Valid SQL queries:", valid_queries)
print("Invalid entries:", invalid_entries)
print("Unique IDs:", len(ids))

if valid_queries == len(dataset) and invalid_entries == 0 and ids == set(range(1, len(dataset) + 1)):
    print("DATASET VALIDATION SUCCESSFUL")
else:
    print("DATASET NEEDS CORRECTIONS")

connection.close()
