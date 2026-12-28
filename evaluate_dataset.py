
import json
import sqlite3

with open("data/text_to_sql_dataset.json", "r", encoding="utf-8") as file:
    dataset = json.load(file)

connection = sqlite3.connect("file:database/college.db?mode=ro", uri=True)
cursor = connection.cursor()

valid_entries = 0
successful_queries = 0
failed_queries = 0
seen_ids = set()
seen_questions = set()

for entry in dataset:
    entry_id = entry.get("id")
    question = entry.get("question")
    sql = entry.get("sql")

    if not entry_id or not question or not sql:
        print("Invalid entry:", entry)
        continue

    if entry_id in seen_ids:
        print("Duplicate ID:", entry_id)
        continue

    normalized_question = question.strip().lower()

    if normalized_question in seen_questions:
        print("Duplicate question:", question)
        continue

    seen_ids.add(entry_id)
    seen_questions.add(normalized_question)
    valid_entries += 1

    if not sql.strip().lower().startswith("select"):
        print("Rejected query:", entry_id)
        failed_queries += 1
        continue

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
    print("Execution success rate:",
          round(successful_queries / valid_entries * 100, 2), "%")

connection.close()
