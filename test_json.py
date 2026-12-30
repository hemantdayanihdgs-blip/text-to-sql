import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

print("Total questions:", len(dataset))

for item in dataset:
    print(item["id"], item["question"])
