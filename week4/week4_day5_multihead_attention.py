
import torch
import torch.nn as nn
import torch.nn.functional as F
import math

torch.manual_seed(42)

print("\n========== WEEK 4 DAY 5: MULTI-HEAD ATTENTION ==========")

print("\n========== PART 1: INPUT ==========")

batch_size = 2
sequence_length = 5
embedding_dim = 16
num_heads = 4

x = torch.randn(batch_size, sequence_length, embedding_dim)

print("Input shape:", x.shape)
print("Embedding dimension:", embedding_dim)
print("Number of heads:", num_heads)

print("\n========== PART 2: HEAD DIMENSION ==========")

head_dim = embedding_dim // num_heads

print("Head dimension:", head_dim)
print("Total head dimensions:", head_dim * num_heads)

print("\n========== PART 3: CREATE Q, K AND V ==========")

query_layer = nn.Linear(embedding_dim, embedding_dim)
key_layer = nn.Linear(embedding_dim, embedding_dim)
value_layer = nn.Linear(embedding_dim, embedding_dim)

Q = query_layer(x)
K = key_layer(x)
V = value_layer(x)

print("Q shape:", Q.shape)
print("K shape:", K.shape)
print("V shape:", V.shape)

print("\n========== PART 4: SPLIT INTO HEADS ==========")

def split_heads(tensor, num_heads):
    batch_size, sequence_length, embedding_dim = tensor.shape
    head_dim = embedding_dim // num_heads

    tensor = tensor.reshape(
        batch_size,
        sequence_length,
        num_heads,
        head_dim
    )

    return tensor.transpose(1, 2)

Q_heads = split_heads(Q, num_heads)
K_heads = split_heads(K, num_heads)
V_heads = split_heads(V, num_heads)

print("Q heads shape:", Q_heads.shape)
print("K heads shape:", K_heads.shape)
print("V heads shape:", V_heads.shape)

print("\n========== PART 5: ATTENTION FOR EACH HEAD ==========")

scores = torch.matmul(
    Q_heads,
    K_heads.transpose(-2, -1)
)

scaled_scores = scores / math.sqrt(head_dim)

attention_weights = F.softmax(
    scaled_scores,
    dim=-1
)

head_outputs = torch.matmul(
    attention_weights,
    V_heads
)

print("Attention scores shape:", scores.shape)
print("Attention weights shape:", attention_weights.shape)
print("Head outputs shape:", head_outputs.shape)

print("Head 1 attention weights:")
print(attention_weights[:, 0])

print("\n========== PART 6: CONCATENATE HEADS ==========")

combined = head_outputs.transpose(1, 2).contiguous()

combined = combined.reshape(
    batch_size,
    sequence_length,
    embedding_dim
)

print("Combined output shape:", combined.shape)

print("\n========== PART 7: OUTPUT PROJECTION ==========")

output_layer = nn.Linear(embedding_dim, embedding_dim)

final_output = output_layer(combined)

print("Final output shape:", final_output.shape)
print("Final output:")
print(final_output)

print("\n========== PART 8: BUILD MULTI-HEAD ATTENTION CLASS ==========")

class MultiHeadAttention(nn.Module):
    def __init__(self, embedding_dim, num_heads):
        super().__init__()

        if embedding_dim % num_heads != 0:
            raise ValueError(
                "Embedding dimension must be divisible by number of heads"
            )

        self.embedding_dim = embedding_dim
        self.num_heads = num_heads
        self.head_dim = embedding_dim // num_heads

        self.query = nn.Linear(embedding_dim, embedding_dim)
        self.key = nn.Linear(embedding_dim, embedding_dim)
        self.value = nn.Linear(embedding_dim, embedding_dim)
        self.output = nn.Linear(embedding_dim, embedding_dim)

    def forward(self, x, mask=None):
        batch_size, sequence_length, embedding_dim = x.shape

        Q = self.query(x)
        K = self.key(x)
        V = self.value(x)

        Q = Q.reshape(
            batch_size,
            sequence_length,
            self.num_heads,
            self.head_dim
        ).transpose(1, 2)

        K = K.reshape(
            batch_size,
            sequence_length,
            self.num_heads,
            self.head_dim
        ).transpose(1, 2)

        V = V.reshape(
            batch_size,
            sequence_length,
            self.num_heads,
            self.head_dim
        ).transpose(1, 2)

        scores = torch.matmul(
            Q,
            K.transpose(-2, -1)
        ) / math.sqrt(self.head_dim)

        if mask is not None:
            scores = scores.masked_fill(
                ~mask,
                float("-inf")
            )

        weights = F.softmax(scores, dim=-1)

        attention_output = torch.matmul(weights, V)

        attention_output = attention_output.transpose(
            1, 2
        ).contiguous()

        attention_output = attention_output.reshape(
            batch_size,
            sequence_length,
            self.embedding_dim
        )

        output = self.output(attention_output)

        return output, weights

print("\n========== PART 9: TEST OUR CLASS ==========")

custom_attention = MultiHeadAttention(
    embedding_dim,
    num_heads
)

custom_output, custom_weights = custom_attention(x)

print("Custom output shape:", custom_output.shape)
print("Custom weights shape:", custom_weights.shape)

print("\n========== PART 10: CAUSAL MASK ==========")

causal_mask = torch.tril(
    torch.ones(sequence_length, sequence_length)
).bool()

causal_mask = causal_mask[None, None, :, :]

causal_output, causal_weights = custom_attention(
    x,
    causal_mask
)

print("Causal mask:")
print(causal_mask[0, 0])

print("Causal attention weights:")
print(causal_weights[0, 0])

print("Causal output shape:", causal_output.shape)

print("\n========== PART 11: PADDING MASK ==========")

padding_mask = torch.tensor([
    [1, 1, 1, 1, 0],
    [1, 1, 1, 0, 0]
], dtype=torch.bool)

padding_attention_mask = padding_mask[:, None, None, :]

padding_output, padding_weights = custom_attention(
    x,
    padding_attention_mask
)

print("Padding mask:")
print(padding_mask)

print("Padding attention weights:")
print(padding_weights)

print("Padding output shape:", padding_output.shape)

print("\n========== PART 12: PYTORCH BUILT-IN COMPARISON ==========")

builtin_attention = nn.MultiheadAttention(
    embed_dim=embedding_dim,
    num_heads=num_heads,
    batch_first=True
)

builtin_output, builtin_weights = builtin_attention(
    x, x, x,
    need_weights=True
)

print("Built-in output shape:", builtin_output.shape)
print("Built-in weights shape:", builtin_weights.shape)

print("\n========== PART 13: TEXT-TO-SQL EXAMPLE ==========")

vocabulary = {
    "show": 0,
    "students": 1,
    "from": 2,
    "cse": 3,
    "whose": 4,
    "cgpa": 5,
    "above": 6,
    "find": 7,
    "courses": 8,
    "credits": 9
}

question = "show students from cse whose cgpa above"

words = question.split()

token_ids = torch.tensor([
    [vocabulary[word] for word in words]
])

embedding_layer = nn.Embedding(
    len(vocabulary),
    embedding_dim
)

question_embeddings = embedding_layer(token_ids)

text_attention = MultiHeadAttention(
    embedding_dim,
    num_heads
)

text_output, text_weights = text_attention(
    question_embeddings
)

print("Question:", question)
print("Tokens:", words)
print("Token IDs:", token_ids)
print("Question embedding shape:", question_embeddings.shape)
print("Multi-head output shape:", text_output.shape)
print("Attention weights shape:", text_weights.shape)

print("\n========== PART 14: EXERCISES ==========")

print("\nExercise A: Change the number of heads from 4 to 2.")

print("\nExercise B: Change embedding_dim from 16 to 32.")

print("\nExercise C: Compare attention weights from head 0 and head 1.")

print("\nExercise D: Try 8 attention heads.")

print("\nExercise E: Change the Text-to-SQL question.")

print("\nExercise F: Try embedding_dim=15 and num_heads=4 and observe the error.")

print("\n========== DAY 5 COMPLETED ==========")
