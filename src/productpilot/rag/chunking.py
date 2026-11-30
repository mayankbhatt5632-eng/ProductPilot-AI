
"""Text chunking for ProductPilot AI RAG pipeline."""

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter

from .ingest import load_feedback_documents


def split_feedback_documents(
    documents: list[Document],
    chunk_size: int = 500,
    chunk_overlap: int = 75,
) -> list[Document]:
    """
    Split feedback documents into smaller chunks.

    Metadata from the original documents is preserved.
    """

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", ". ", " ", ""],
    )

    chunks = splitter.split_documents(documents)

    return chunks


if __name__ == "__main__":
    documents = load_feedback_documents()

    chunks = split_feedback_documents(documents)

    print("\nPRODUCTPILOT AI - DOCUMENT CHUNKING")
    print("=" * 50)
    print(f"Original documents: {len(documents)}")
    print(f"Generated chunks: {len(chunks)}")

    if chunks:
        print("\nSample chunk:")
        print(chunks[0].page_content)

        print("\nSample metadata:")
        print(chunks[0].metadata)
