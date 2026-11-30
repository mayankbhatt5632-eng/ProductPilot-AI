
"""Persistent ChromaDB vector storage for ProductPilot AI."""

from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from ..config import PROJECT_ROOT
from .chunking import split_feedback_documents
from .ingest import load_feedback_documents


# Local embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# ChromaDB configuration
CHROMA_DIR = PROJECT_ROOT / "data" / "vector_store"
COLLECTION_NAME = "productpilot_customer_feedback"


def get_embedding_model():
    """Load the local Sentence Transformers embedding model."""

    return HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )


def get_vector_store() -> Chroma:
    """Connect to the persistent ChromaDB collection."""

    CHROMA_DIR.mkdir(parents=True, exist_ok=True)

    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embedding_model(),
        persist_directory=str(CHROMA_DIR),
    )


def build_vector_store():
    """Extract, chunk, embed and store customer feedback."""

    print("\nPRODUCTPILOT AI - CHROMADB VECTOR STORE")
    print("=" * 55)

    # Step 1: Extract feedback
    documents = load_feedback_documents()
    print(f"Original documents: {len(documents)}")

    # Step 2: Chunk feedback
    chunks = split_feedback_documents(documents)
    print(f"Generated chunks: {len(chunks)}")

    if not chunks:
        raise RuntimeError("No feedback chunks available.")

    # Step 3: Initialize vector store
    vector_store = get_vector_store()

    # Step 4: Generate stable IDs
    indexed_chunks = []

    for index, chunk in enumerate(chunks):
        source = chunk.metadata["source"]
        record_id = chunk.metadata["record_id"]
        chunk_id = f"{source}_{record_id}_{index}"

        indexed_chunks.append((chunk_id, chunk))

    # Step 5: Identify missing chunks
    existing_ids = set(vector_store.get(include=[])["ids"])

    new_items = [
        (chunk_id, chunk)
        for chunk_id, chunk in indexed_chunks
        if chunk_id not in existing_ids
    ]

    print(f"Previously stored vectors: {len(existing_ids)}")
    print(f"New chunks to index: {len(new_items)}")

    # Step 6: Add new embeddings in batches
    batch_size = 100

    for start in range(0, len(new_items), batch_size):
        batch = new_items[start:start + batch_size]

        vector_store.add_documents(
            documents=[chunk for _, chunk in batch],
            ids=[chunk_id for chunk_id, _ in batch],
        )

        processed = min(start + batch_size, len(new_items))
        print(f"Indexed {processed}/{len(new_items)} new chunks")

    # Step 7: Display final summary
    total_vectors = vector_store._collection.count()

    print("\nINDEXING SUMMARY")
    print("-" * 55)
    print(f"Original documents: {len(documents)}")
    print(f"Generated chunks: {len(chunks)}")
    print(f"New vectors indexed: {len(new_items)}")
    print(f"Total vectors in ChromaDB: {total_vectors}")
    print(f"Storage location: {CHROMA_DIR}")

    return vector_store


if __name__ == "__main__":
    build_vector_store()
