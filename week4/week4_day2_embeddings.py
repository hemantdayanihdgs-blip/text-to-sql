
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(42)

print("\n========== WEEK 4 DAY 2: EMBEDDINGS ==========")

print("\n========== PART 1: TOKEN IDs ==========")

token_ids = torch.tensor([0, 2, 4, 1])

print("Token IDs:", token_ids)
print("Shape:", token_ids.shape)
print("Data type:", token_ids.dtype)

print("\n========== PART 2: CREATE EMBEDDING LAYER ==========")

vocab_size = 5
embedding_dim = 3

embedding_layer = nn.Embedding(vocab_size, embedding_dim)

print("Embedding layer:", embedding_layer)
print("Embedding weight:")
print(embedding_layer.weight)
print("Weight shape:", embedding_layer.weight.shape)

print("\n========== PART 3: LOOK UP EMBEDDINGS ==========")

embeddings = embedding_layer(token_ids)

print("Input IDs:", token_ids)
print("Output embeddings:")
print(embeddings)
print("Output shape:", embeddings.shape)

print("\n========== PART 4: UNDERSTANDING DIMENSIONS ==========")

embedding_8 = nn.Embedding(20, 8)
embedding_16 = nn.Embedding(20, 16)
embedding_32 = nn.Embedding(20, 32)

sample_ids = torch.tensor([1, 5, 8, 12])

print("8 dimensions:", embedding_8(sample_ids).shape)
print("16 dimensions:", embedding_16(sample_ids).shape)
print("32 dimensions:", embedding_32(sample_ids).shape)

print("\n========== PART 5: BATCH EMBEDDINGS ==========")

batch_ids = torch.tensor([
    [0, 1, 2, 3],
    [2, 3, 4, 1]
])

batch_embeddings = embedding_layer(batch_ids)

print("Batch token IDs:")
print(batch_ids)
print("Batch ID shape:", batch_ids.shape)
print("Batch embedding shape:", batch_embeddings.shape)
print("Batch embeddings:")
print(batch_embeddings)

print("\n========== PART 6: COSINE SIMILARITY ==========")

vector_a = torch.tensor([1.0, 2.0, 3.0])
vector_b = torch.tensor([1.1, 2.1, 3.1])
vector_c = torch.tensor([-2.0, 1.0, -1.0])

similarity_ab = F.cosine_similarity(
    vector_a.unsqueeze(0),
    vector_b.unsqueeze(0)
)

similarity_ac = F.cosine_similarity(
    vector_a.unsqueeze(0),
    vector_c.unsqueeze(0)
)

print("Similarity A and B:", similarity_ab.item())
print("Similarity A and C:", similarity_ac.item())

print("\n========== PART 7: EMBEDDINGS CAN BE TRAINED ==========")

train_embedding = nn.Embedding(5, 4)

optimizer = torch.optim.SGD(
    train_embedding.parameters(),
    lr=0.1
)

input_ids = torch.tensor([0, 1, 2])
target = torch.ones(3, 4)

before_training = train_embedding.weight.detach().clone()

optimizer.zero_grad()

output = train_embedding(input_ids)
loss = F.mse_loss(output, target)

loss.backward()
optimizer.step()

after_training = train_embedding.weight.detach()

print("Loss:", loss.item())
print("Weights before training:")
print(before_training)
print("Weights after training:")
print(after_training)
print("Weights changed:", not torch.equal(before_training, after_training))

print("\n========== PART 8: EMBEDDING A TEXT QUESTION ==========")

vocabulary = {
    "show": 0,
    "students": 1,
    "with": 2,
    "cgpa": 3,
    "above": 4,
    "courses": 5,
    "credits": 6,
    "find": 7
}

question = "show students with cgpa above"

words = question.split()

ids = torch.tensor([
    vocabulary[word]
    for word in words
])

text_embedding = nn.Embedding(len(vocabulary), 6)

question_vectors = text_embedding(ids)

print("Question:", question)
print("Tokens:", words)
print("Token IDs:", ids)
print("Embedding shape:", question_vectors.shape)
print("Question embeddings:")
print(question_vectors)

print("\n========== PART 9: EXERCISES ==========")

exercise_ids = torch.tensor([
    [0, 1, 2],
    [7, 1, 3],
    [0, 5, 6]
])

exercise_embedding = nn.Embedding(8, 10)

exercise_output = exercise_embedding(exercise_ids)

print("Exercise input:")
print(exercise_ids)
print("Exercise output shape:", exercise_output.shape)

print("\nExercise A: Change embedding_dim from 10 to 20.")
print("Exercise B: Add another sentence with three token IDs.")
print("Exercise C: Change vocab_size to 12 and test token ID 10.")
print("Exercise D: Compare cosine similarity between two embedding vectors.")

print("\n========== PART 10: YOUR OWN EXPERIMENT ==========")

custom_vocab_size = int(input("Enter vocabulary size: "))
custom_embedding_dim = int(input("Enter embedding dimension: "))

if custom_vocab_size <= 0 or custom_embedding_dim <= 0:
    print("Both values must be positive.")
else:
    custom_layer = nn.Embedding(
        custom_vocab_size,
        custom_embedding_dim
    )

    custom_id = int(input("Enter a token ID: "))

    if custom_id < 0 or custom_id >= custom_vocab_size:
        print("Token ID is outside the vocabulary.")
    else:
        custom_vector = custom_layer(
            torch.tensor([custom_id])
        )

        print("Embedding vector:", custom_vector)
        print("Embedding shape:", custom_vector.shape)

print("\n========== DAY 2 COMPLETED ==========")
