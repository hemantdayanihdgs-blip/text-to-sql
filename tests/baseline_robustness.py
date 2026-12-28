import json
import re
from pathlib import Path
from difflib import get_close_matches

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "data" / "text_to_sql_dataset.json"

def normalize(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return " ".join(text.split())

test_cases = [
    {"question": "Which students scored more than 8.5?", "expected_id": 4, "category": "Rewording"},
    {"question": "Give me students with CGPA under 8.5", "expected_id": None, "category": "Reversed comparison"},
    {"question": "List learners from the CSE department", "expected_id": 3, "category": "Rewording"},
    {"question": "Show me everyone studying ECE", "expected_id": None, "category": "Different branch"},
    {"question": "Who are the three weakest students academically?", "expected_id": None, "category": "Reversed ranking"},
    {"question": "Display the three highest CGPA holders", "expected_id": 7, "category": "Rewording"},
    {"question": "How many learners are in each branch?", "expected_id": 11, "category": "Synonym"},
    {"question": "Tell me the total student strength", "expected_id": 8, "category": "Synonym"},
    {"question": "What is the mean CGPA across the college?", "expected_id": 9, "category": "Synonym"},
    {"question": "Show courses with at least three credits", "expected_id": 17, "category": "Rewording"},
    {"question": "Which subjects have no students taking them?", "expected_id": 30, "category": "Rewording"},
    {"question": "Find learners who have not registered for a course", "expected_id": 25, "category": "Rewording"},
    {"question": "Which students perform better than their branch average?", "expected_id": 36, "category": "Rewording"},
    {"question": "Show the top two students from every department", "expected_id": 59, "category": "Rewording"},
    {"question": "Rank students from lowest CGPA to highest", "expected_id": None, "category": "Reversed ranking"},
    {"question": "Which professor handles the most student registrations?", "expected_id": 31, "category": "Approximate mapping"},
    {"question": "Find courses with enrollment above the average", "expected_id": 39, "category": "Rewording"},
    {"question": "Show the previous CGPA for every student", "expected_id": 54, "category": "Rewording"},
    {"question": "How many students are there?", "expected_id": 8, "category": "Short wording"},
    {"question": "Show students who study in the IT branch", "expected_id": 21, "category": "Rewording"}
]

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    dataset = json.load(file)

question_map = {
    normalize(item["question"]): item
    for item in dataset
}

correct_matches = 0
wrong_matches = 0
no_matches = 0
supported_tests = 0
unsupported_tests = 0
supported_no_matches = 0
unsupported_rejections = 0
unsupported_false_positives = 0

print("\n========== BASELINE ROBUSTNESS TEST ==========\n")

for index, test in enumerate(test_cases, start=1):
    question = normalize(test["question"])
    expected_id = test["expected_id"]

    matches = get_close_matches(
        question,
        list(question_map.keys()),
        n=1,
        cutoff=0.75
    )

    if expected_id is None:
        unsupported_tests += 1

        if not matches:
            actual_id = None
            status = "CORRECTLY REJECTED"
            unsupported_rejections += 1
            no_matches += 1
        else:
            actual_id = question_map[matches[0]]["id"]
            status = "FALSE POSITIVE"
            unsupported_false_positives += 1

    else:
        supported_tests += 1

        if not matches:
            actual_id = None
            status = "NO MATCH"
            supported_no_matches += 1
            no_matches += 1
        else:
            actual_id = question_map[matches[0]]["id"]

            if actual_id == expected_id:
                status = "CORRECT"
                correct_matches += 1
            else:
                status = "WRONG MATCH"
                wrong_matches += 1

    print(f"\nTest {index}: {test['question']}")
    print("Category:", test["category"])
    print("Expected ID:", expected_id)
    print("Actual ID:", actual_id)
    print("Status:", status)

print("\n========== FINAL RESULTS ==========")
print("Total tests:", len(test_cases))
print("Correct matches:", correct_matches)
print("Wrong matches:", wrong_matches)
print("No matches:", no_matches)

print("\n========== SUPPORTED QUESTIONS ==========")
print("Supported tests:", supported_tests)
print("Correct matches:", correct_matches)
print("Wrong matches:", wrong_matches)
print("No matches:", supported_no_matches)

if supported_tests:
    print(
        "Supported match accuracy:",
        round(correct_matches / supported_tests * 100, 2),
        "%"
    )

print("\n========== UNSUPPORTED QUESTIONS ==========")
print("Unsupported tests:", unsupported_tests)
print("Correctly rejected:", unsupported_rejections)
print("False positives:", unsupported_false_positives)

if unsupported_tests:
    print(
        "Unsupported rejection rate:",
        round(unsupported_rejections / unsupported_tests * 100, 2),
        "%"
    )
