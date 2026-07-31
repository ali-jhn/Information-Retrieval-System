# Persian Information Retrieval System

A Persian information retrieval project that implements and compares two search approaches:

1. **Classical lexical retrieval** using Persian text preprocessing, a positional inverted index, TF-IDF weighting, document-length normalization, and champion lists.
2. **Semantic retrieval** using ParsBERT document embeddings and cosine-similarity ranking.

The project is organized as two independent pipelines under `Classic_IR/` and `Parsbert/`.

## Features

### Classical retrieval

- Persian character and number normalization
- Custom tokenization and punctuation removal
- Persian verb-form processing
- Hazm-based lemmatization utilities
- Positional inverted index with term frequencies and token positions
- Automatic removal of the 50 most frequent terms
- TF-IDF document weighting with length normalization
- Champion lists containing the 20 highest-weighted documents per term
- Interactive top-k search with titles, URLs, scores, contents, and query latency

### Semantic retrieval

- Document encoding with `HooshvareLab/bert-base-parsbert-uncased`
- ParsBERT `[CLS]` embeddings for Persian documents and queries
- Cached document embeddings stored as JSON
- Cosine-similarity ranking
- Top-k retrieval using a heap-based selection method
- Interactive display of document IDs, similarity scores, contents, and query latency

## Retrieval pipelines

### Classical pipeline

```text
Persian news dataset
        |
        v
Normalization and tokenization
        |
        v
Positional inverted index
        |
        v
TF-IDF and length normalization
        |
        v
Champion lists
        |
        v
Ranked lexical retrieval
```

### Semantic pipeline

```text
Persian documents
        |
        v
ParsBERT document embeddings
        |
        v
Cached JSON embeddings
        |
        v
ParsBERT query embedding
        |
        v
Cosine similarity
        |
        v
Top-k semantic retrieval
```

## Project structure

```text
.
├── Classic_IR/
│   ├── main.py                    # Builds and serializes the classical indexes
│   ├── search_engine.py           # Interactive TF-IDF search
│   ├── utils.py                   # Persian preprocessing and index data structures
│   ├── positional_indexes_file    # Serialized positional index
│   ├── champion_list_file         # Serialized champion lists
│   └── Report.pdf
├── Parsbert/
│   ├── phase_1_code.py            # Generates and stores document embeddings
│   ├── phase_2_code.py            # Runs semantic top-k retrieval
│   ├── similarity.py              # ParsBERT embedding and cosine similarity
│   ├── IR_bonus_dataset.json
│   ├── phase_1_results/           # Precomputed document embeddings
│   ├── parsbert/                  # Tokenizer and model configuration files
│   └── Report.pdf
├── IR-Project-Exam-Dey1403_40013010_AliJahan.pdf
└── README.md
```

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux or macOS:

```bash
source .venv/bin/activate
```

Install the required packages:

```bash
pip install hazm numpy torch transformers tqdm
```

## Dataset setup

### Classical pipeline

Place the Persian news dataset at:

```text
Classic_IR/Dataset/IR_data_news_12k.json
```

The JSON object is expected to use document IDs as keys. Each document must contain:

```json
{
  "content": "document text",
  "title": "document title",
  "url": "document URL"
}
```

The classical dataset is not included in the repository.

### Semantic pipeline

The semantic pipeline reads:

```text
Parsbert/IR_bonus_dataset.json
```

Each document must contain a `content` field.

## Running the classical search engine

Move into the classical implementation:

```bash
cd Classic_IR
```

Build the positional index, TF-IDF weights, and champion lists:

```bash
python main.py
```

Then start the interactive search engine:

```bash
python search_engine.py
```

Enter a Persian query at the prompt. Enter `end` to exit.

The search engine returns the top-ranked documents with their title, score, URL, content, and elapsed retrieval time.

## Running semantic retrieval

Move into the semantic implementation:

```bash
cd Parsbert
```

Generate document embeddings:

```bash
python phase_1_code.py
```

Run semantic search:

```bash
python phase_2_code.py
```

The query and all documents are represented with ParsBERT embeddings. Documents are ranked by cosine similarity, and the five most similar documents are displayed by default.


## Implementation details

### Classical scoring

For each term \(t\) in document \(d\), the implementation computes a logarithmically scaled TF-IDF weight and applies document-length normalization. Query scores are obtained by accumulating the normalized weights of matching terms. Champion lists restrict scoring to the 20 strongest postings for each term.

### Semantic scoring

ParsBERT produces a 768-dimensional representation from the final hidden state of the `[CLS]` token. The query vector is compared with cached document vectors using cosine similarity:

```text
similarity(query, document) =
    dot(query, document) / (norm(query) * norm(document))
```

## Technologies

- Python
- Hazm
- NumPy
- PyTorch
- Hugging Face Transformers
- ParsBERT

## Notes

- The classic and semantic systems are separate implementations and use different datasets.
- The classical pipeline prioritizes exact lexical evidence and efficient index-based ranking.
- The ParsBERT pipeline supports semantic matching when a relevant document does not share all query terms.
- Model weights are downloaded from Hugging Face when the semantic scripts are run.
