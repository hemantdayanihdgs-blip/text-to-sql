# Week 4: NLP Foundations and Transformer Architecture

Week 4 connects natural language processing (NLP) with the neural-network foundations from Week 3. The lessons build from converting text into token IDs to representing tokens as vectors, adding position information, calculating attention and combining these operations inside Transformer blocks.

**Project connection:** these lessons prepare the foundations for working with pretrained language models and Text-to-SQL. The Day 7 program is a small SQL-intent classifier trained on a tiny hand-written dataset. It is an educational experiment, not a SQL generator and not a replacement for the repository's fuzzy-retrieval baseline.

## Week 4 roadmap

| Day | Topic | Main outcome |
|---|---|---|
| 1 | NLP foundations and tokenization | Convert text into tokens and token IDs; understand vocabulary, special tokens, padding and attention masks. |
| 2 | Embeddings | Map token IDs to trainable numerical vectors and inspect vector dimensions and similarity. |
| 3 | Positional encoding | Add sequence-position information to token representations. |
| 4 | Attention mechanism | Understand queries, keys, values, attention scores, softmax and masking. |
| 5 | Multi-head attention | Run multiple attention heads in parallel and combine their outputs. |
| 6 | Transformer architecture | Combine attention, feed-forward networks, residual connections and normalization. |
| 7 | Practical NLP mini-project | Train a small Transformer encoder classifier for four SQL-related intent categories. |

## 1. NLP and tokenization

**Natural language processing (NLP)** is the area of computing concerned with processing and learning from human language.

A model does not directly process a sentence as human-readable meaning. A tokenizer converts text into units called **tokens** and maps those tokens to integer IDs.

Example (illustrative only):

`"show all students"` → `["show", "all", "students"]` → `[12, 8, 31]`

- **Token:** a unit produced by a tokenizer. Depending on the tokenizer, it may be a word, subword, punctuation mark or other unit.
- **Vocabulary:** the tokenizer's mapping between tokens and IDs.
- **Token ID:** integer representing a token in a particular vocabulary.
- **Special token:** a token with a specific role, such as start, separator, padding or unknown.
- **Padding:** adding padding tokens so sequences in a batch have equal lengths.
- **Attention mask:** identifies positions the model should attend to or ignore, according to the model's convention.
- **Unknown token:** fallback representation when a tokenizer cannot represent an input unit directly.

A subword tokenizer such as WordPiece can split an unfamiliar word into smaller known pieces. Token IDs are specific to a tokenizer vocabulary. IDs from different tokenizers are not interchangeable.

### Tokenization flow

```mermaid
flowchart TD
 A[Raw natural-language question] --> B[Tokenizer]
 B --> C[Tokens]
 C --> D[Vocabulary lookup]
 D --> E[Token IDs]
 E --> F[Padding and attention mask]
 F --> G[Model input]
```

## 2. Embeddings

An **embedding** maps a token ID to a dense numerical vector. An embedding layer is a trainable lookup table.

For vocabulary size (V) and embedding dimension (d), the table has shape:

`(V, d)`

For a batch of token sequences with shape `(batch, sequence_length)`, the embedding output has shape:

`(batch, sequence_length, embedding_dimension)`

A token ID is an integer index. Its embedding is a vector of learned values. Similarity between embeddings can be explored with cosine similarity, but randomly initialized embeddings do not automatically contain useful semantic relationships. Training is what can shape them.

## 3. Positional encoding

Self-attention by itself does not inherently encode the order in which tokens appeared. Position information is therefore supplied to the model.

A common introductory method is sinusoidal positional encoding:

`PE(pos, 2i) = sin(pos / 10000^(2i/d))`

`PE(pos, 2i+1) = cos(pos / 10000^(2i/d))`

The positional vector is commonly added to the token embedding:

`input_representation = token_embedding + positional_encoding`

Other architectures use learned position embeddings, relative position methods or rotary position embeddings (RoPE). Sinusoidal addition is one method, not a universal rule for every modern Transformer.

## 4. Attention mechanism

Attention allows a token representation to combine information from other token positions.

The three learned projections are:

`Q = XW_Q`, `K = XW_K`, `V = XW_V`

Scaled dot-product attention is:

`Attention(Q,K,V) = softmax(QK^T / sqrt(d_k)) V`

- **Query (Q):** represents what a position is looking for.
- **Key (K):** represents what each position offers for matching.
- **Value (V):** contains the information combined using attention weights.
- **Attention score:** compatibility score between a query and keys.
- **Softmax:** converts scores into normalized weights.
- **Mask:** prevents attention to disallowed positions, such as padding or future tokens in causal attention.

### Attention flow

```mermaid
flowchart TD
 A[Input representations X] --> B[Project to Q, K and V]
 B --> C[Calculate Q times K transpose]
 C --> D[Scale scores]
 D --> E[Apply optional mask]
 E --> F[Softmax weights]
 F --> G[Weighted sum of V]
 G --> H[Contextual output]
```

A padding mask commonly prevents valid queries from attending to padded key positions. A full model must also ensure padded query outputs do not contaminate pooling or loss calculations.

## 5. Multi-head attention

Multi-head attention runs several attention operations in parallel. Each head has its own learned projections and can learn different relationships.

`head_i = Attention(Q_i, K_i, V_i)`

`MultiHead(X) = Concat(head_1, ..., head_h) W_O`

If the embedding dimension is (d) and the number of heads is (h), a common arrangement uses:

`head_dimension = d / h`

Therefore (d) must be divisible by (h) in this arrangement.

The heads are concatenated and projected back to the model embedding dimension. Multi-head attention does not mean that each head is assigned a manually specified linguistic job. The patterns are learned.

## 6. Transformer architecture

A Transformer is built by stacking processing blocks.

### Encoder block

A standard encoder block includes:

1. Multi-head self-attention.
2. Residual connection and layer normalization.
3. Position-wise feed-forward network.
4. Residual connection and layer normalization.

The feed-forward network is usually a pair of linear layers with a non-linear activation between them. It is applied independently at each token position.

A **residual connection** adds a block's input to its transformed output. It helps information and gradients flow through deeper networks.

**Layer normalization** normalizes feature values within each token representation to support stable training.

The original Transformer paper uses post-normalization blocks. Many later architectures use pre-normalization, where normalization is placed before the attention or feed-forward sublayer. The exact arrangement varies.

### Encoder, decoder and model families

| Architecture | Typical behaviour | Example |
|---|---|---|
| Encoder-only | Builds contextual representations of input text | BERT |
| Decoder-only | Autoregressively predicts the next token using causal attention | GPT-style models |
| Encoder-decoder | Encoder processes input; decoder generates output using self-attention and cross-attention | T5 |

**Causal masking** prevents a decoder position from attending to future output positions. **Cross-attention** lets a decoder use representations produced by an encoder. Standard decoder-only GPT-style architectures do not have this encoder cross-attention stage.

### Transformer overview

```mermaid
flowchart TD
 A[Token IDs] --> B[Token embeddings]
 B --> C[Add position information]
 C --> D[Transformer encoder blocks]
 D --> E[Contextual token representations]
 E --> F[Task-specific output head]
 F --> G[Classification or other prediction]
```

## 7. Day 7 practical mini-project

The included script `week4_day7_practical_nlp.py` trains a small Transformer encoder classifier on 32 hand-written examples. It predicts one of four simplified SQL-related categories:

| Class ID | Category | Example intent |
|---:|---|---|
| 0 | SELECT | Retrieve records |
| 1 | FILTER | Retrieve records with a condition |
| 2 | AGGREGATE | Count, total or average |
| 3 | ORDER | Sort or rank |

### Pipeline

```mermaid
flowchart TD
 A[Question examples and category labels] --> B[Simple word tokenizer]
 B --> C[Build vocabulary]
 C --> D[Encode and pad token IDs]
 D --> E[Embedding layer]
 E --> F[Sinusoidal positional encoding]
 F --> G[Two Transformer encoder layers]
 G --> H[Masked mean pooling]
 H --> I[Classification head]
 I --> J[Four class scores]
 J --> K[Cross-entropy loss and optimizer during training]
```

The model uses:
- A small vocabulary built from the training examples and test examples together. This is a controlled demonstration, not a leakage-safe production vocabulary pipeline.
- A fixed maximum sequence length derived from this tiny dataset.
- A 75/25 random train/test split.
- An embedding dimension of 32, four attention heads and two encoder layers.
- A feed-forward hidden dimension of 64.
- Cross-entropy loss and Adam with learning rate 0.001.
- Masked mean pooling to combine non-padding token representations.

**Evaluation caution:** the dataset is very small, the split is not stratified, and the vocabulary is built before splitting. The resulting test accuracy is only a demonstration of the training pipeline. It is not a reliable estimate of generalization and must not be reported as Text-to-SQL accuracy. Confidence scores are model softmax scores, not calibrated probabilities.

### Run the practical script

From the repository root with the project's PyTorch environment active:

```powershell
python week4/week4_day7_practical_nlp.py
```

Expected output includes device, vocabulary size, training/test counts, periodic training loss, test accuracy and predictions for five custom questions. Exact scores and predictions depend on the training run and environment.

## 8. Exercises

1. Change the embedding dimension from 32 to 64 and keep the number of attention heads compatible.
2. Try two and eight attention heads. Compare tensor shapes and training behaviour.
3. Change the learning rate from 0.001 to 0.0001 and 0.01. Observe loss changes.
4. Increase the number of encoder layers from two to three.
5. Add five new examples per category. Keep each question and label aligned.
6. Try wording that does not appear in the training dataset.
7. Inspect the attention mask and explain why padded positions are excluded.
8. Explain why a category classifier cannot produce a complete SQL query.

### Theory questions

1. What is the difference between a token and a token ID?
2. Why are embeddings vectors rather than single scalar values?
3. Why does a Transformer need position information?
4. Explain Query, Key and Value.
5. What does the softmax operation do in attention?
6. Why do we use multiple attention heads?
7. What is the role of the feed-forward network?
8. Why are residual connections useful?
9. What is the difference between causal masking and padding masking?
10. Compare encoder-only, decoder-only and encoder-decoder models.
11. What does pooling do in the Day 7 classifier?
12. Why is the Day 7 test score not evidence of Text-to-SQL performance?

## 9. Connection to the existing Text-to-SQL project

At the end of Week 4, the active command-line baseline uses strict, parameterized SQL templates for a small set of supported questions. It is not a trained Transformer or general-purpose Text-to-SQL model. The Day 7 classifier predicts a broad intent category only; it does not generate SQL. See the root README, results.md and failure_log.md for the current implementation status and evaluation limitations.

Week 4 establishes vocabulary for future model work:
- Tokenization and embeddings provide numerical text representations.
- Attention and Transformers provide a way to contextualize question and schema tokens.
- Week 5 will investigate prompting, pretrained models and evaluation.
- Later weeks will investigate fine-tuning and schema retrieval.

A future Text-to-SQL pipeline must still retrieve relevant schema, generate SQL, validate it safely, execute it with restricted permissions and evaluate semantic correctness. The Day 7 classifier does none of those tasks.

## 10. Week 4 revision checklist

- [ ] Explain NLP and tokenization.
- [ ] Explain vocabulary, token IDs, special tokens and padding.
- [ ] Explain embeddings and embedding dimensions.
- [ ] Explain why position information is needed.
- [ ] Derive the scaled dot-product attention pipeline.
- [ ] Explain Q, K, V and attention masks.
- [ ] Explain multi-head attention and head dimensions.
- [ ] Explain Transformer encoder blocks.
- [ ] Compare encoder-only, decoder-only and encoder-decoder architectures.
- [ ] Explain causal masking, cross-attention, residual connections and LayerNorm.
- [ ] Run the Day 7 mini-project.
- [ ] Complete practical modifications and theory questions.
- [ ] Explain why this mini-project is not a trained Text-to-SQL generator.

## 11. Week 5 preview

Week 5 moves from architecture foundations to using pretrained language models for Text-to-SQL:
- Pretrained language models and inference.
- Prompt engineering for SQL generation.
- Schema-aware prompting.
- Spider dataset structure and examples.
- Exact-match and execution-based evaluation.
- Testing a base model on Text-to-SQL examples.

Only measured results should be added to the project results files after the corresponding experiment has actually been run.
