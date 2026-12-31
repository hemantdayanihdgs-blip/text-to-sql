import re
import math
import random
from collections import Counter

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader

random.seed(42)
torch.manual_seed(42)

device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

questions = [
    "show all students",
    "display every student",
    "list all learners",
    "show student names",
    "display all student records",
    "find every student",
    "show students and their branches",
    "list student information",
    "find students above 8.5 cgpa",
    "show students below 7 cgpa",
    "find learners from cse",
    "show students with cgpa greater than 9",
    "list students from ece",
    "find students with cgpa less than 8",
    "show students whose branch is it",
    "find students with cgpa equal to 8.5",
    "count all students",
    "how many students are there",
    "calculate average cgpa",
    "find total student strength",
    "count students in each branch",
    "calculate the mean cgpa",
    "show number of students in each department",
    "find the total number of learners",
    "sort students by cgpa",
    "show highest cgpa first",
    "list students in descending order of cgpa",
    "find top students",
    "rank students by cgpa",
    "show lowest cgpa first",
    "sort learners alphabetically",
    "display students in ascending order"
]

labels = (
    [0] * 8 +
    [1] * 8 +
    [2] * 8 +
    [3] * 8
)

label_names = ["SELECT", "FILTER", "AGGREGATE", "ORDER"]

def tokenize(text):
    return re.findall(r"[a-z0-9.]+", text.lower())

tokenized_questions = [tokenize(q) for q in questions]

counter = Counter(
    token for sentence in tokenized_questions for token in sentence
)

vocabulary = {
    "<PAD>": 0,
    "<UNK>": 1
}

for token in counter:
    vocabulary[token] = len(vocabulary)

max_length = max(len(q) for q in tokenized_questions)

def encode_question(question):
    tokens = tokenize(question)

    ids = [
        vocabulary.get(token, vocabulary["<UNK>"])
        for token in tokens
    ]

    ids = ids[:max_length]

    ids += [vocabulary["<PAD>"]] * (max_length - len(ids))

    return torch.tensor(ids, dtype=torch.long)


class QuestionDataset(Dataset):
    def __init__(self, questions, labels):
        self.questions = questions
        self.labels = labels

    def __len__(self):
        return len(self.questions)

    def __getitem__(self, index):
        return (
            encode_question(self.questions[index]),
            torch.tensor(self.labels[index], dtype=torch.long)
        )


indices = list(range(len(questions)))
random.shuffle(indices)
split = int(len(indices) * 0.75)

train_indices = indices[:split]
test_indices = indices[split:]

train_questions = [questions[i] for i in train_indices]
train_labels = [labels[i] for i in train_indices]

test_questions = [questions[i] for i in test_indices]
test_labels = [labels[i] for i in test_indices]

train_dataset = QuestionDataset(train_questions, train_labels)
test_dataset = QuestionDataset(test_questions, test_labels)

train_loader = DataLoader(
    train_dataset,
    batch_size=8,
    shuffle=True
)

test_loader = DataLoader(
    test_dataset,
    batch_size=8
)


class PositionalEncoding(nn.Module):
    def __init__(self, embedding_dim, max_length):
        super().__init__()

        positions = torch.arange(max_length).unsqueeze(1)
        dimensions = torch.arange(0, embedding_dim, 2)

        angles = positions * torch.exp(
            -math.log(10000.0) * dimensions / embedding_dim
        )

        encoding = torch.zeros(max_length, embedding_dim)

        encoding[:, 0::2] = torch.sin(angles)
        encoding[:, 1::2] = torch.cos(
            angles[:, :embedding_dim // 2]
        )

        self.register_buffer(
            "encoding",
            encoding.unsqueeze(0)
        )

    def forward(self, x):
        return x + self.encoding[:, :x.size(1), :]


class SQLQuestionClassifier(nn.Module):
    def __init__(
        self,
        vocab_size,
        embedding_dim=32,
        num_heads=4,
        hidden_dim=64,
        num_classes=4
    ):
        super().__init__()

        self.embedding = nn.Embedding(
            vocab_size,
            embedding_dim,
            padding_idx=0
        )

        self.position = PositionalEncoding(
            embedding_dim,
            max_length
        )

        self.encoder = nn.TransformerEncoderLayer(
            d_model=embedding_dim,
            nhead=num_heads,
            dim_feedforward=hidden_dim,
            batch_first=True
        )

        self.transformer = nn.TransformerEncoder(
            self.encoder,
            num_layers=2
        )

        self.classifier = nn.Sequential(
            nn.Linear(embedding_dim, hidden_dim),
            nn.GELU(),
            nn.Linear(hidden_dim, num_classes)
        )

    def forward(self, input_ids):
        padding_mask = input_ids == 0

        x = self.embedding(input_ids)
        x = self.position(x)

        x = self.transformer(
            x,
            src_key_padding_mask=padding_mask
        )

        valid_tokens = (~padding_mask).unsqueeze(-1)
        x = x.masked_fill(~valid_tokens, 0)

        pooled = x.sum(dim=1) / valid_tokens.sum(dim=1).clamp(min=1)

        return self.classifier(pooled)


model = SQLQuestionClassifier(
    vocab_size=len(vocabulary)
).to(device)

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

epochs = 40

print("Device:", device)
print("Vocabulary size:", len(vocabulary))
print("Training examples:", len(train_dataset))
print("Testing examples:", len(test_dataset))
print("\nStarting training...\n")

for epoch in range(epochs):
    model.train()
    total_loss = 0

    for input_ids, targets in train_loader:
        input_ids = input_ids.to(device)
        targets = targets.to(device)

        optimizer.zero_grad()

        predictions = model(input_ids)

        loss = criterion(predictions, targets)

        loss.backward()

        optimizer.step()

        total_loss += loss.item()

    if (epoch + 1) % 5 == 0:
        average_loss = total_loss / len(train_loader)

        print(
            f"Epoch {epoch + 1}/{epochs} "
            f"| Loss: {average_loss:.4f}"
        )


model.eval()

correct = 0
total = 0

with torch.no_grad():
    for input_ids, targets in test_loader:
        input_ids = input_ids.to(device)
        targets = targets.to(device)

        predictions = model(input_ids)
        predicted_labels = predictions.argmax(dim=1)

        correct += (predicted_labels == targets).sum().item()
        total += targets.size(0)

accuracy = correct / total * 100

print("\nEvaluation results")
print("Correct predictions:", correct)
print("Total test examples:", total)
print(f"Test accuracy: {accuracy:.2f}%")


def predict(question):
    model.eval()
    input_ids = encode_question(question).unsqueeze(0).to(device)

    with torch.no_grad():
        output = model(input_ids)

        probabilities = torch.softmax(output, dim=1)

        predicted_class = output.argmax(dim=1).item()

    return (
        label_names[predicted_class],
        probabilities[0, predicted_class].item() * 100
    )


print("\nCustom question predictions")

custom_questions = [
    "show all learners",
    "find students with cgpa above 8",
    "count students",
    "sort students by name",
    "calculate average cgpa"
]

for question in custom_questions:
    category, confidence = predict(question)
    print("\nQuestion:", question)
    print("Predicted category:", category)
    print(f"Model confidence: {confidence:.2f}%")

print("\nWeek 4 practical NLP experiment completed.")
