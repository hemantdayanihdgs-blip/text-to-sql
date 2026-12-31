
import math
import torch
import torch.nn as nn
import torch.nn.functional as F

torch.manual_seed(42)

print("\n========== WEEK 4 DAY 4: ATTENTION ==========")

print("\n========== PART 1: INPUT EMBEDDINGS ==========")

batch_size = 1
sequence_length = 4
embedding_dim = 8

x = torch.randn(batch_size, sequence_length, embedding_dim)

print("Input:")
print(x)
print("Input shape:", x.shape)

print("\n========== PART 2: CREATE QUERY, KEY AND VALUE ==========")

query_layer = nn.Linear(embedding_dim, embedding_dim)
key_layer = nn.Linear(embedding_dim, embedding_dim)
value_layer = nn.Linear(embedding_dim, embedding_dim)

Q = query_layer(x)
K = key_layer(x)
V = value_layer(x)

print("Query shape:", Q.shape)
print("Key shape:", K.shape)
print("Value shape:", V.shape)

print("\n========== PART 3: CALCULATE ATTENTION SCORES ==========")

scores = torch.matmul(Q, K.transpose(-2, -1))

print("Attention scores:")
print(scores)
print("Scores shape:", scores.shape)

print("\n========== PART 4: SCALE ATTENTION SCORES ==========")

d_k = K.shape[-1]

scaled_scores = scores / math.sqrt(d_k)

print("Scaled scores:")
print(scaled_scores)

print("\n========== PART 5: APPLY SOFTMAX ==========")

attention_weights = F.softmax(scaled_scores, dim=-1)

print("Attention weights:")
print(attention_weights)

print("Row sums:")
print(attention_weights.sum(dim=-1))

print("\n========== PART 6: CALCULATE ATTENTION OUTPUT ==========")

output = torch.matmul(attention_weights, V)

print("Attention output:")
print(output)
print("Output shape:", output.shape)

print("\n========== PART 7: BUILD CAUSAL MASK ==========")

causal_mask = torch.triu(
    torch.ones(sequence_length, sequence_length),
    diagonal=1
).bool()

print("Causal mask:")
print(causal_mask)

masked_scores = scaled_scores.masked_fill(
    causal_mask,
    float("-inf")
)

causal_weights = F.softmax(masked_scores, dim=-1)

causal_output = torch.matmul(causal_weights, V)

print("Causal attention weights:")
print(causal_weights)

print("Causal output shape:", causal_output.shape)

print("\n========== PART 8: BUILD PADDING MASK ==========")

padding_mask = torch.tensor([
    [1, 1, 1, 0]
], dtype=torch.bool)

padding_scores = scaled_scores.masked_fill(
    ~padding_mask[:, None, None, :],
    float("-inf")
)

padding_weights = F.softmax(padding_scores, dim=-1)

padding_output = torch.matmul(padding_weights, V)

print("Padding mask:")
print(padding_mask)

print("Padding attention weights:")
print(padding_weights)

print("Padding output shape:", padding_output.shape)

print("\n========== PART 9: CREATE ATTENTION FUNCTION ==========")

def scaled_dot_product_attention(Q, K, V, mask=None):
    d_k = Q.shape[-1]

    scores = torch.matmul(Q, K.transpose(-2, -1))
    scores = scores / math.sqrt(d_k)

    if mask is None:
        weights = F.softmax(scores, dim=-1)
    else:
        mask = mask.to(device=scores.device, dtype=torch.bool)
        scores = scores.masked_fill(~mask, torch.finfo(scores.dtype).min)
        weights = F.softmax(scores, dim=-1)
        valid_rows = mask.any(dim=-1, keepdim=True)
        weights = weights.masked_fill(~valid_rows, 0.0)

    output = torch.matmul(weights, V)

    return output, weights

custom_output, custom_weights = scaled_dot_product_attention(
    Q, K, V
)

print("Custom attention output:")
print(custom_output)

print("Custom attention weights:")
print(custom_weights)

print(
    "Matches manual calculation:",
    torch.allclose(custom_output, output)
)

print("\n========== PART 10: BUILT-IN PYTORCH ATTENTION ==========")

builtin_output = F.scaled_dot_product_attention(
    Q, K, V
)

print("Built-in output shape:", builtin_output.shape)

print(
    "Matches custom attention:",
    torch.allclose(builtin_output, custom_output, atol=1e-5)
)

print("\n========== PART 11: TEXT-TO-SQL EXAMPLE ==========")

vocabulary = {
    "show": 0,
    "students": 1,
    "with": 2,
    "cgpa": 3,
    "above": 4,
    "find": 5,
    "courses": 6,
    "credits": 7
}

question = "show students with cgpa above"

words = question.split()

token_ids = torch.tensor([
    [vocabulary[word] for word in words]
])

embedding_layer = nn.Embedding(len(vocabulary), embedding_dim)

question_embeddings = embedding_layer(token_ids)

Q_text = query_layer(question_embeddings)
K_text = key_layer(question_embeddings)
V_text = value_layer(question_embeddings)

text_output, text_weights = scaled_dot_product_attention(
    Q_text,
    K_text,
    V_text
)

print("Question:", question)
print("Tokens:", words)
print("Token IDs:", token_ids)
print("Attention weights:")
print(text_weights)
print("Output shape:", text_output.shape)

print("\n========== PART 12: EXERCISES ==========")

print("\nExercise A: Change embedding_dim from 8 to 16.")

print("\nExercise B: Change sequence_length from 4 to 6.")

print("\nExercise C: Inspect the attention weights and verify that rows sum to 1.")

print("\nExercise D: Enable causal masking and inspect the upper triangle.")

print("\nExercise E: Change the input question in Part 11.")

print("\nExercise F: Compare attention outputs with and without padding masks.")

print("\n========== DAY 4 COMPLETED ==========")
