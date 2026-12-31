
import torch
import torch.nn as nn
import math

torch.manual_seed(42)

print("\n========== WEEK 4 DAY 3: POSITIONAL ENCODING ==========")

print("\n========== PART 1: TOKEN EMBEDDINGS ==========")

vocab_size = 10
embedding_dim = 8

token_embedding = nn.Embedding(vocab_size, embedding_dim)

token_ids = torch.tensor([1, 3, 5, 7])

embeddings = token_embedding(token_ids)

print("Token IDs:", token_ids)
print("Token embeddings:")
print(embeddings)
print("Embedding shape:", embeddings.shape)

print("\n========== PART 2: POSITION IDS ==========")

sequence_length = token_ids.shape[0]

position_ids = torch.arange(sequence_length)

print("Position IDs:", position_ids)

print("\n========== PART 3: LEARNED POSITION EMBEDDINGS ==========")

max_length = 20

position_embedding = nn.Embedding(max_length, embedding_dim)

position_vectors = position_embedding(position_ids)

print("Position vectors:")
print(position_vectors)
print("Position embedding shape:", position_vectors.shape)

print("\n========== PART 4: COMBINE TOKEN AND POSITION EMBEDDINGS ==========")

combined_embeddings = embeddings + position_vectors

print("Token embeddings:")
print(embeddings)

print("Position embeddings:")
print(position_vectors)

print("Combined representations:")
print(combined_embeddings)

print("Combined shape:", combined_embeddings.shape)

print("\n========== PART 5: BUILD SINUSOIDAL POSITIONAL ENCODING ==========")

def sinusoidal_encoding(max_length, embedding_dim):
    encoding = torch.zeros(max_length, embedding_dim)

    positions = torch.arange(max_length).unsqueeze(1)

    dimensions = torch.arange(0, embedding_dim, 2)

    divisor = torch.exp(
        dimensions * (-math.log(10000.0) / embedding_dim)
    )

    encoding[:, 0::2] = torch.sin(positions * divisor)

    encoding[:, 1::2] = torch.cos(positions * divisor[:encoding[:, 1::2].shape[1]])

    return encoding

sinusoidal_positions = sinusoidal_encoding(20, embedding_dim)

print("Sinusoidal encoding:")
print(sinusoidal_positions)

print("Sinusoidal shape:", sinusoidal_positions.shape)

print("\n========== PART 6: ADD SINUSOIDAL ENCODING ==========")

sinusoidal_for_question = sinusoidal_positions[:sequence_length]

sinusoidal_combined = embeddings + sinusoidal_for_question

print("Combined sinusoidal representations:")
print(sinusoidal_combined)

print("Output shape:", sinusoidal_combined.shape)

print("\n========== PART 7: COMPARE TWO WORD ORDERS ==========")

sentence_a = torch.tensor([1, 3, 5])
sentence_b = torch.tensor([5, 3, 1])

sentence_a_embeddings = token_embedding(sentence_a)
sentence_b_embeddings = token_embedding(sentence_b)

sentence_positions = sinusoidal_positions[:3]

sentence_a_final = sentence_a_embeddings + sentence_positions
sentence_b_final = sentence_b_embeddings + sentence_positions

print("Sentence A token IDs:", sentence_a)
print("Sentence B token IDs:", sentence_b)

print("Sentence A final representations:")
print(sentence_a_final)

print("Sentence B final representations:")
print(sentence_b_final)

print(
    "Representations are different:",
    not torch.allclose(sentence_a_final, sentence_b_final)
)

print("\n========== PART 8: BATCH POSITIONAL ENCODING ==========")

batch_ids = torch.tensor([
    [1, 3, 5, 7],
    [2, 4, 6, 8]
])

batch_embeddings = token_embedding(batch_ids)

batch_positions = sinusoidal_positions[:batch_ids.shape[1]]

batch_final = batch_embeddings + batch_positions.unsqueeze(0)

print("Batch token IDs:")
print(batch_ids)

print("Batch embedding shape:", batch_embeddings.shape)
print("Position encoding shape:", batch_positions.shape)
print("Final batch shape:", batch_final.shape)

print("\n========== PART 9: TEXT-TO-SQL EXAMPLE ==========")

vocabulary = {
    "show": 0,
    "students": 1,
    "with": 2,
    "cgpa": 3,
    "above": 4,
    "find": 5,
    "courses": 6,
    "credits": 7,
    "from": 8,
    "department": 9
}

question = "show students with cgpa above"

words = question.split()

ids = torch.tensor([vocabulary[word] for word in words])

text_vectors = token_embedding(ids)

text_positions = sinusoidal_positions[:len(words)]

text_final = text_vectors + text_positions

print("Question:", question)
print("Words:", words)
print("Token IDs:", ids)
print("Final representation shape:", text_final.shape)
print("Final representation:")
print(text_final)

print("\n========== PART 10: EXERCISES ==========")

exercise_ids = torch.tensor([1, 2, 3, 4, 5])

exercise_embeddings = token_embedding(exercise_ids)

exercise_positions = sinusoidal_positions[:5]

exercise_final = exercise_embeddings + exercise_positions

print("Exercise input:", exercise_ids)
print("Exercise output shape:", exercise_final.shape)

print("\nExercise A: Change embedding_dim from 8 to 16.")

print("\nExercise B: Change sequence length from 4 to 6.")

print("\nExercise C: Reverse the token IDs and compare representations.")

print("\nExercise D: Replace sinusoidal encoding with learned positional embeddings.")

print("\nExercise E: Change max_length from 20 to 30.")

print("\n========== DAY 3 COMPLETED ==========")
