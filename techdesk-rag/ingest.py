from pathlib import Path

import json
import time

from embeddings import (
    EMBEDDING_MODEL,
    EMBEDDING_DIMENSIONS,
    generate_embeddings,
)


KNOWLEDGE_DIR = Path("knowledge")
CHUNK_SIZE = 100
INDEX_PATH = Path("data/index.json")


def load_documents(directory: Path) -> list[dict[str, str]]:
    documents = []

    for file_path in sorted(directory.glob("*.md")):
        text = file_path.read_text(encoding="utf-8")

        documents.append({
            "source": file_path.name,
            "text": text,
        })

    return documents


def chunk_text(text: str, chunk_size: int = CHUNK_SIZE) -> list[str]:
    words = text.split()
    chunks = []

    for start in range(0, len(words), chunk_size):
        chunk_words = words[start:start + chunk_size]
        chunk = " ".join(chunk_words)

        chunks.append(chunk)

    return chunks


def build_chunks(
    documents: list[dict[str, str]],
) -> list[dict[str, str]]:
    all_chunks = []

    for document in documents:
        source = document["source"]
        text = document["text"]

        chunks = chunk_text(text)
        document_name = Path(source).stem

        for index, chunk in enumerate(chunks, start=1):
            all_chunks.append({
                "id": f"{document_name}-{index:03d}",
                "source": source,
                "text": chunk,
            })

    return all_chunks


def save_index(index: dict, path: Path) -> None:
    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    path.write_text(
        json.dumps(index, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )


def main():
    documents = load_documents(KNOWLEDGE_DIR)
    print(f"Documents loaded: {len(documents)}")

    chunks = build_chunks(documents)
    print(f"Chunks generated: {len(chunks)}")

    if not chunks:
        raise ValueError("No document chunks found.")

    texts = [chunk["text"] for chunk in chunks]

    print("Generating document embeddings...")

    start_time = time.perf_counter()

    vectors = generate_embeddings(
        texts=texts,
        task_type="RETRIEVAL_DOCUMENT",
    )

    elapsed_time = time.perf_counter() - start_time

    print(
        f"Generated {len(vectors)} embeddings "
        f"in {elapsed_time:.2f} seconds."
    )

    records = []

    for chunk, vector in zip(chunks, vectors, strict=True):
        records.append({
            "id": chunk["id"],
            "source": chunk["source"],
            "text": chunk["text"],
            "embedding": vector,
        })

    index = {
        "embedding_model": EMBEDDING_MODEL,
        "embedding_dimensions": EMBEDDING_DIMENSIONS,
        "chunk_size": CHUNK_SIZE,
        "chunks": records,
    }

    save_index(index, INDEX_PATH)

    print(f"Knowledge index saved to {INDEX_PATH}")
    print("Ingestion completed successfully.")



if __name__ == "__main__":
    main()
