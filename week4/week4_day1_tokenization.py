
import re
from transformers import AutoTokenizer

print("\n========== WEEK 4 DAY 1: NLP AND TOKENIZATION ==========")

questions = [
    "Show me all students",
    "Find students with CGPA above 8.5",
    "List courses having at least 3 credits",
    "Which students belong to the CSE department?"
]

print("\n========== PART 1: BASIC TEXT PROCESSING ==========")

text = "Show me all students with CGPA above 8.5!"

lowercase_text = text.lower()
cleaned_text = re.sub(r"[^\w\s.]", "", lowercase_text)
tokens = cleaned_text.split()

print("Original text:", text)
print("Lowercase text:", lowercase_text)
print("Cleaned text:", cleaned_text)
print("Tokens:", tokens)
print("Number of tokens:", len(tokens))

print("\n========== PART 2: BUILDING A SIMPLE VOCABULARY ==========")

vocabulary = {}

for question in questions:
    words = question.lower().split()
    for word in words:
        if word not in vocabulary:
            vocabulary[word] = len(vocabulary)

print("Vocabulary:", vocabulary)

sample_question = "Show students with CGPA above 8.5"
sample_tokens = sample_question.lower().split()

token_ids = [
    vocabulary.get(token, -1)
    for token in sample_tokens
]

print("Question:", sample_question)
print("Tokens:", sample_tokens)
print("Token IDs:", token_ids)
print("-1 means the token is not present in our vocabulary.")

print("\n========== PART 3: REAL HUGGING FACE TOKENIZER ==========")

tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

for question in questions:
    print("\nQuestion:", question)
    tokens = tokenizer.tokenize(question)
    ids = tokenizer.convert_tokens_to_ids(tokens)

    print("Tokens:", tokens)
    print("Token IDs:", ids)

print("\n========== PART 4: SPECIAL TOKENS ==========")

question = "Show students with CGPA above 8.5"

encoded = tokenizer(
    question,
    add_special_tokens=True
)

print("Original question:", question)
print("Tokens:", tokenizer.convert_ids_to_tokens(encoded["input_ids"]))
print("Input IDs:", encoded["input_ids"])
print("Special tokens:", tokenizer.special_tokens_map)

print("\n========== PART 5: ATTENTION MASK ==========")

encoded = tokenizer(
    question,
    padding="max_length",
    truncation=True,
    max_length=16
)

print("Input IDs:", encoded["input_ids"])
print("Attention Mask:", encoded["attention_mask"])

print("\n========== PART 6: BATCH TOKENIZATION ==========")

batch = tokenizer(
    questions,
    padding=True,
    truncation=True
)

for index, question in enumerate(questions):
    print("\nQuestion:", question)
    print("Input IDs:", batch["input_ids"][index])
    print("Attention Mask:", batch["attention_mask"][index])

print("\n========== PART 7: DECODING ==========")

encoded = tokenizer("Find students with CGPA above 8.5")
decoded = tokenizer.decode(encoded["input_ids"])

print("Input IDs:", encoded["input_ids"])
print("Decoded text:", decoded)

print("\n========== PART 8: UNKNOWN AND UNFAMILIAR WORDS ==========")

unusual_text = "Find students with supercalifragilisticexpialidocious CGPA"

unusual_tokens = tokenizer.tokenize(unusual_text)
unusual_ids = tokenizer.convert_tokens_to_ids(unusual_tokens)

print("Original:", unusual_text)
print("Tokens:", unusual_tokens)
print("Token IDs:", unusual_ids)
print("Unknown token:", tokenizer.unk_token)

print("\n========== PART 9: DAY 1 EXERCISES ==========")

exercise_1 = "Show all courses with 4 credits"
exercise_2 = "Find learners from the IT department"
exercise_3 = "Display students whose CGPA is greater than 9.0"

exercise_questions = [
    exercise_1,
    exercise_2,
    exercise_3
]

for index, question in enumerate(exercise_questions, start=1):
    tokens = tokenizer.tokenize(question)
    ids = tokenizer.convert_tokens_to_ids(tokens)

    print(f"\nExercise {index}")
    print("Question:", question)
    print("Tokens:", tokens)
    print("Token IDs:", ids)

print("\n========== PART 10: YOUR OWN TESTS ==========")

custom_question = input("\nEnter your own Text-to-SQL question: ")

custom_tokens = tokenizer.tokenize(custom_question)
custom_ids = tokenizer.convert_tokens_to_ids(custom_tokens)

print("Tokens:", custom_tokens)
print("Token IDs:", custom_ids)
print("Decoded:", tokenizer.decode(custom_ids))

print("\n========== DAY 1 COMPLETED ==========")
