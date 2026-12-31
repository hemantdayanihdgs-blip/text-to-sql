
import math
import torch
import torch.nn as nn

torch.manual_seed(42)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

class PositionalEncoding(nn.Module):
    def __init__(self, embedding_dim, max_length=100):
        super().__init__()

        positions = torch.arange(max_length).unsqueeze(1)
        dimensions = torch.arange(0, embedding_dim, 2)

        angles = positions * torch.exp(
            -math.log(10000.0) * dimensions / embedding_dim
        )

        encoding = torch.zeros(max_length, embedding_dim)
        encoding[:, 0::2] = torch.sin(angles)
        encoding[:, 1::2] = torch.cos(angles[:, :embedding_dim // 2])

        self.register_buffer("encoding", encoding.unsqueeze(0))

    def forward(self, x):
        return x + self.encoding[:, :x.size(1), :]


class TransformerEncoderBlock(nn.Module):
    def __init__(self, embedding_dim, num_heads, hidden_dim):
        super().__init__()

        self.attention = nn.MultiheadAttention(
            embedding_dim,
            num_heads,
            batch_first=True
        )

        self.norm1 = nn.LayerNorm(embedding_dim)
        self.norm2 = nn.LayerNorm(embedding_dim)

        self.feed_forward = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, embedding_dim)
        )

    def forward(self, x):
        attention_output, _ = self.attention(x, x, x)

        x = self.norm1(x + attention_output)

        feed_forward_output = self.feed_forward(x)

        x = self.norm2(x + feed_forward_output)

        return x


class TransformerDecoderBlock(nn.Module):
    def __init__(self, embedding_dim, num_heads, hidden_dim):
        super().__init__()

        self.self_attention = nn.MultiheadAttention(
            embedding_dim,
            num_heads,
            batch_first=True
        )

        self.cross_attention = nn.MultiheadAttention(
            embedding_dim,
            num_heads,
            batch_first=True
        )

        self.feed_forward = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, embedding_dim)
        )

        self.norm1 = nn.LayerNorm(embedding_dim)
        self.norm2 = nn.LayerNorm(embedding_dim)
        self.norm3 = nn.LayerNorm(embedding_dim)

    def forward(self, x, encoder_output, causal_mask):
        self_attention_output, _ = self.self_attention(
            x, x, x,
            attn_mask=causal_mask
        )

        x = self.norm1(x + self_attention_output)

        cross_attention_output, _ = self.cross_attention(
            x,
            encoder_output,
            encoder_output
        )

        x = self.norm2(x + cross_attention_output)

        feed_forward_output = self.feed_forward(x)

        x = self.norm3(x + feed_forward_output)

        return x


class SmallTransformer(nn.Module):
    def __init__(
        self,
        vocab_size,
        embedding_dim=16,
        num_heads=4,
        hidden_dim=32
    ):
        super().__init__()

        self.embedding = nn.Embedding(vocab_size, embedding_dim)
        self.position = PositionalEncoding(embedding_dim)

        self.encoder = TransformerEncoderBlock(
            embedding_dim,
            num_heads,
            hidden_dim
        )

        self.decoder = TransformerDecoderBlock(
            embedding_dim,
            num_heads,
            hidden_dim
        )

        self.output_layer = nn.Linear(embedding_dim, vocab_size)

    def forward(self, source_ids, target_ids):
        source = self.embedding(source_ids)
        source = self.position(source)

        encoder_output = self.encoder(source)

        target = self.embedding(target_ids)
        target = self.position(target)

        sequence_length = target.size(1)

        causal_mask = torch.triu(
            torch.ones(
                sequence_length,
                sequence_length,
                device=target.device,
                dtype=torch.bool
            ),
            diagonal=1
        )

        decoder_output = self.decoder(
            target,
            encoder_output,
            causal_mask
        )

        predictions = self.output_layer(decoder_output)

        return predictions, encoder_output, decoder_output


vocab_size = 100
embedding_dim = 16
num_heads = 4
hidden_dim = 32

model = SmallTransformer(
    vocab_size,
    embedding_dim,
    num_heads,
    hidden_dim
).to(device)

source_ids = torch.tensor([
    [10, 20, 30, 40, 50],
    [11, 21, 31, 41, 51]
], device=device)

target_ids = torch.tensor([
    [1, 5, 8, 9],
    [1, 6, 7, 9]
], device=device)

predictions, encoder_output, decoder_output = model(
    source_ids,
    target_ids
)

print("Device:", device)
print("Source IDs:", source_ids.shape)
print("Target IDs:", target_ids.shape)
print("Encoder output:", encoder_output.shape)
print("Decoder output:", decoder_output.shape)
print("Predictions:", predictions.shape)

print("\nPrediction for first batch, first position:")
print(predictions[0, 0])

predicted_ids = predictions.argmax(dim=-1)

print("\nPredicted token IDs:")
print(predicted_ids)

print("\nTotal parameters:", sum(p.numel() for p in model.parameters()))

print("\nTransformer forward pass completed successfully.")
