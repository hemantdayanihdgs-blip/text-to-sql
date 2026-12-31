
import sys
import json
import re
import math
import random
import collections
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.dont_write_bytecode = True

from score import score_query
from db import get_readonly_connection
from parameterized_retrieval import generate_sql

import torch
import torch.nn.functional as F

random.seed(7)

connection = get_readonly_connection()


def run_retrieval(cases, tag):
    counts = collections.Counter()
    failures = []

    for question, reference_sql, ordered in cases:
        if reference_sql is None:
            try:
                generated_sql = generate_sql(question)
            except Exception as error:
                counts["generator_error"] += 1
                failures.append((question, f"GENERATOR ERROR: {error}"))
                continue

            if generated_sql is None:
                counts["refused"] += 1
            else:
                counts["answered_wrongly"] += 1
                failures.append((question, generated_sql))

            continue

        try:
            reference_rows = connection.execute(reference_sql).fetchall()
        except Exception as error:
            counts["reference_sql_error"] += 1
            failures.append((question, f"REFERENCE ERROR: {error}"))
            continue

        if not reference_rows:
            counts["empty_reference_skipped"] += 1
            continue

        try:
            generated_sql = generate_sql(question)
        except Exception as error:
            counts["generator_error"] += 1
            failures.append((question, f"GENERATOR ERROR: {error}"))
            continue

        if generated_sql is None:
            counts["no_answer"] += 1
            continue

        try:
            result = score_query(
                connection,
                generated_sql,
                reference_sql,
                ordered
            )
            if result.get("match"):
                counts["correct"] += 1
            else:
                counts["wrong"] += 1
                failures.append((question, generated_sql))
        except Exception as error:
            counts["execution_error"] += 1
            failures.append((question, f"EXECUTION ERROR: {error}"))

    print(f"\n{tag}: generated={len(cases)}")
    print(f"Counts: {dict(counts)}")

    if failures:
        print(f"\n{tag} failures:")
        for question, details in failures:
            print(f"QUESTION: {question}")
            print(f"DETAIL: {details}")
            print("-" * 60)


S = "SELECT * FROM students"

prefixes = [
    "Find students whose",
    "Show students whose",
    "List students whose",
    "Which students have",
    "Get all students with",
    "Display learners with",
    "Give me students with",
    "I want to see students whose"
]

operators = [
    ("greater than", ">"),
    ("less than", "<"),
    ("at least", ">="),
    ("at most", "<="),
    ("above", ">"),
    ("below", "<"),
    ("exactly", "=")
]

A = [
    (
        f"{p} CGPA {word} {value / 10}{ending}",
        f"{S} WHERE cgpa {operator} {value / 10}",
        False
    )
    for p in prefixes
    for word, operator in operators
    for value in range(70, 100)
    for ending in ["", "?", "."]
]

run_retrieval(A, "cgpa_compare")

B = [
    (
        f"{p} CGPA between {low / 10} and {high / 10}",
        f"{S} WHERE cgpa BETWEEN {low / 10} AND {high / 10}",
        False
    )
    for p in prefixes
    for low in range(70, 96)
    for high in range(low + 1, low + 8)
]

run_retrieval(B, "cgpa_between")

number_words = [
    "one", "two", "three", "four", "five",
    "six", "seven", "eight", "nine", "ten"
]

C = [
    (
        f"{verb} the {direction} {number} students {phrase}",
        f"{S} ORDER BY cgpa {sql_direction} LIMIT {limit}",
        True
    )
    for verb in ["Find", "Show", "List", "Display", "Get"]
    for direction, sql_direction in [("top", "DESC"), ("bottom", "ASC")]
    for limit in range(1, 11)
    for number in [str(limit), number_words[limit - 1]]
    for phrase in [
        "according to CGPA",
        "by CGPA",
        "based on CGPA",
        "ranked by CGPA"
    ]
]

run_retrieval(C, "top_bottom_n")

D = [
    (
        f"{prefix} {branch} {suffix}",
        f"{S} WHERE branch='{branch}'",
        False
    )
    for prefix in [
        "Find students belonging to the",
        "Show students from the",
        "List all students in the",
        "Who studies in the",
        "Display learners of the",
        "Get students of"
    ]
    for branch in ["CSE", "ECE", "IT"]
    for suffix in [
        "branch",
        "department",
        "stream",
        "branch please",
        "branch."
    ]
]

run_retrieval(D, "branch")

U = [
    (f"{verb} {subject}", None, False)
    for verb in [
        "Delete",
        "Update",
        "Drop",
        "Show the salary of",
        "Show the address of",
        "Show the phone number of",
        "Predict next year's",
        "Email all"
    ]
    for subject in [
        "all students",
        "the students table",
        "every faculty member",
        "all courses",
        "CSE students",
        "the top three students",
        "students with CGPA above 8.5",
        "enrollments",
        "the database",
        "Aarav",
        "ECE students",
        "each course"
    ]
]

run_retrieval(U, "unsupported")


def load_function(file_path, function_name):
    source = file_path.read_text(encoding="utf-8")
    start = source.index(f"def {function_name}")
    return_pos = source.index("return", start)
    end = source.find("\n\n", return_pos)

    if end == -1:
        end = len(source)

    namespace = {
        "torch": torch,
        "math": math,
        "F": F
    }

    exec(source[start:end], namespace)
    return namespace[function_name]


attention_file = ROOT / "week4" / "week4_day4_attention.py"
attention = load_function(
    attention_file,
    "scaled_dot_product_attention"
)

torch.manual_seed(0)

attention_mismatches = 0
attention_nans = 0
fully_masked_cases = 0

for index in range(3000):
    batch = random.randint(1, 3)
    sequence = random.randint(1, 8)
    dimension = random.choice([1, 4, 8, 16])

    query, key, value = (
        torch.randn(batch, sequence, dimension)
        for _ in range(3)
    )

    mask = None

    if index % 3 == 1:
        mask = torch.ones(sequence, sequence).tril().bool()

    elif index % 3 == 2:
        mask = torch.rand(batch, sequence, sequence) > 0.3

        if index % 30 == 2:
            mask[:, -1, :] = False
            fully_masked_cases += batch

    output, _ = attention(query, key, value, mask)

    reference = F.scaled_dot_product_attention(
        query,
        key,
        value,
        attn_mask=mask
    )

    if torch.isnan(output).any():
        attention_nans += 1

    elif mask is not None and mask.ndim == 3:
        valid_rows = mask.any(dim=-1)

        if valid_rows.any() and not torch.allclose(
            output[valid_rows],
            reference[valid_rows],
            atol=1e-5
        ):
            attention_mismatches += 1

print(
    f"attention: cases=3000 "
    f"mismatches={attention_mismatches} "
    f"nan_batches={attention_nans} "
    f"deliberately_fully_masked_rows={fully_masked_cases}"
)

positional = load_function(
    ROOT / "week4" / "week4_day3_positional_encoding.py",
    "sinusoidal_encoding"
)

positional_mismatches = 0

for _ in range(300):
    length = random.randint(1, 50)
    dimension = random.randint(2, 65)

    actual = positional(length, dimension)

    reference = torch.tensor([
        [
            math.sin(position / 10000 ** (index / dimension))
            if index % 2 == 0
            else math.cos(position / 10000 ** ((index - 1) / dimension))
            for index in range(dimension)
        ]
        for position in range(length)
    ])

    if not torch.allclose(actual, reference, atol=1e-4):
        positional_mismatches += 1

print(
    f"positional_encoding: cases=300 "
    f"mismatches={positional_mismatches}"
)

classifier_file = ROOT / "week4" / "week4_day7_practical_nlp.py"

if not classifier_file.exists():
    print(f"classifier: SKIPPED missing file {classifier_file}")
else:
    print(
        "classifier: present; classifier audit is not run by "
        "this portable harness because the lesson script "
        "trains and prompts interactively."
    )

print(
    f"retrieval_cases={len(A) + len(B) + len(C) + len(D) + len(U)}"
)

print(
    "NOTE: empty reference-result cases are skipped, "
    "not counted as correct."
)

print(
    "NOTE: this harness tests the actual SQL generator, "
    "not fuzzy dataset matching."
)

connection.close()
