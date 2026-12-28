import json
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"
DATABASE_PATH = BASE_DIR / "database" / "college.db"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

connection = sqlite3.connect(DATABASE_PATH.as_uri() + "?mode=ro", uri=True)
allowed_actions = {
    sqlite3.SQLITE_SELECT,
    sqlite3.SQLITE_READ,
    sqlite3.SQLITE_FUNCTION,
    sqlite3.SQLITE_RECURSIVE
}

def authorize(action, arg1, arg2, database_name, trigger_name):
    if action in allowed_actions:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY

connection.set_authorizer(authorize)
cursor = connection.cursor()

valid_entries = 0
successful_queries = 0
failed_queries = 0
seen_ids = set()
seen_questions = set()

for entry in dataset:
    if not isinstance(entry, dict):
        print("Invalid entry:", entry)
        continue

    entry_id = entry.get("id")
    question = entry.get("question")
    sql = entry.get("sql")

    if not isinstance(entry_id, int) or not isinstance(question, str) or not question.strip() or not isinstance(sql, str) or not sql.strip():
        print("Invalid entry:", entry)
        continue

    if entry_id in seen_ids:
        print("Duplicate ID:", entry_id)
        continue

    normalized_question = " ".join(question.lower().split())

    if normalized_question in seen_questions:
        print("Duplicate question:", question)
        continue

    seen_ids.add(entry_id)
    seen_questions.add(normalized_question)
    valid_entries += 1

    try:
        cursor.execute(sql)
        cursor.fetchall()
        successful_queries += 1
        print("PASS:", entry_id, question)

    except sqlite3.Error as error:
        failed_queries += 1
        print("FAIL:", entry_id, error)

print("\n========== EVALUATION ==========")
print("Total entries:", len(dataset))
print("Valid unique entries:", valid_entries)
print("Successful SQL queries:", successful_queries)
print("Failed SQL queries:", failed_queries)

if valid_entries:
    print("Execution success rate:", round(successful_queries / valid_entries * 100, 2), "%")

connection.close()
