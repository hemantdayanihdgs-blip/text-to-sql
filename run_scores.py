import json
from pathlib import Path
from difflib import get_close_matches
from db import get_readonly_connection
from score import score_query

BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"
CASES_PATH = BASE_DIR / "tests" / "baseline_score_cases.json"

def normalize(text):
    return " ".join(text.lower().split())

def main():
    with open(DATASET_PATH, "r", encoding="utf-8") as file:
        dataset = json.load(file)
    with open(CASES_PATH, "r", encoding="utf-8") as file:
        cases = json.load(file)

    question_map = {normalize(item["question"]): item for item in dataset}
    connection = get_readonly_connection()
    correct = 0
    wrong = 0
    no_match = 0

    try:
        for index, case in enumerate(cases, start=1):
            question = normalize(case["question"])
            matches = get_close_matches(question, list(question_map), n=1, cutoff=0.75)

            if not matches:
                no_match += 1
                print(f"{index}. NO MATCH | {case['question']}")
                continue

            candidate = question_map[matches[0]]
            result = score_query(
                connection,
                candidate["sql"],
                case["reference_sql"],
                order_sensitive=case.get("ordered", False)
            )

            if result["match"]:
                correct += 1
                status = "CORRECT"
            else:
                wrong += 1
                status = "WRONG"

            print(f"{index}. {status} | matched dataset ID {candidate['id']} | {case['question']}")
            if not result["match"]:
                print("   " + result["reason"])

    finally:
        connection.close()

    total = len(cases)
    print("\n========== BASELINE SCORE ==========")
    print("Total benchmark inputs:", total)
    print("Correct:", correct)
    print("Wrong:", wrong)
    print("No match:", no_match)
    print("Correct-answer percentage:", round(correct / total * 100, 2) if total else 0, "%")

if __name__ == "__main__":
    main()
