import json

with open("data/text_to_sql_dataset.json", "r") as file:
    dataset = json.load(file)

print("Total questions:", len(dataset))

for item in dataset:
    print(item["id"], item["question"])