
import json
import sqlite3

with open("data/text_to_sql_dataset.json", "r") as file:
    dataset = json.load(file)

connection = sqlite3.connect("database/college.db")
cursor = connection.cursor()

print("TEXT-TO-SQL DATASET VALIDATION")
print("=" * 45)

print("Total examples:", len(dataset))

ids = []
valid_queries = 0

for item in dataset:
    question = item.get("question")
    sql = item.get("sql")
    example_id = item.get("id")

    if not question or not sql or example_id is None:
        print("Invalid dataset entry:", item)
        continue

    if example_id in ids:
        print("Duplicate ID:", example_id)
        continue

    ids.append(example_id)

    try:
        cursor.execute("EXPLAIN " + sql)
        valid_queries += 1
        print("Example", example_id, ": VALID")

    except sqlite3.Error as error:
        print("Example", example_id, ": INVALID")
        print("Error:", error)

print("=" * 45)
print("Valid SQL queries:", valid_queries)
print("Total questions:", len(dataset))

if valid_queries == len(dataset) and len(ids) == len(dataset):
    print("DATASET VALIDATION SUCCESSFUL")
else:
    print("DATASET NEEDS CORRECTIONS")

connection.close()
