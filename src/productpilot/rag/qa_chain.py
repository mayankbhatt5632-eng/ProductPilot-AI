
"""Gemini-powered RAG question answering for ProductPilot AI."""

import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from ..config import PROJECT_ROOT
from .retriever import retrieve_feedback


# Load the environment file from the project root explicitly.
ENV_FILE = PROJECT_ROOT / ".env"
load_dotenv(dotenv_path=ENV_FILE, override=False)


def get_llm():
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise RuntimeError(
            f"GOOGLE_API_KEY not found. Expected environment file at: {ENV_FILE}"
        )

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.2,
        google_api_key=api_key,
    )


def format_context(documents):
    formatted_documents = []

    for index, document in enumerate(documents, start=1):
        metadata = document.metadata

        formatted_documents.append(
            f"""
Feedback {index}:
{document.page_content}

Source: {metadata.get('source', 'unknown')}
Record ID: {metadata.get('record_id', 'unknown')}
Theme: {metadata.get('theme', 'unknown')}
Priority: {metadata.get('priority', 'not applicable')}
"""
        )

    return "\n".join(formatted_documents)


def answer_product_question(question: str, k: int = 5):
    print("\nPRODUCTPILOT AI - RAG QUESTION ANSWERING")
    print("=" * 60)
    print(f"Question: {question}")

    documents = retrieve_feedback(question, k=k)

    if not documents:
        print("\nNo relevant customer feedback was found.")
        return

    context = format_context(documents)
    print("\nRETRIEVED EVIDENCE (CONTEXT SENT TO GEMINI)")
    print("=" * 60)
    print(context)

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """You are ProductPilot AI, an intelligent product management assistant.

Answer product-related questions using only the customer feedback provided.

Instructions:
1. Identify the main customer problems.
2. Summarize recurring themes where evidence supports them.
3. Explain findings clearly.
4. Suggest practical product investigation or improvement actions.
5. Do not invent statistics, customer opinions, or evidence.
6. If context is insufficient, explicitly say so.
7. Reference supporting record IDs when available.
8. Distinguish observed evidence from recommendations."""
        ),
        (
            "human",
            """Customer feedback context:
{context}

Product manager's question:
{question}

Provide a clear, evidence-based answer."""
        ),
    ])

    chain = prompt | get_llm() | StrOutputParser()

    answer = chain.invoke({
        "context": context,
        "question": question,
    })

    print("\nAI-GENERATED PRODUCT INSIGHT")
    print("=" * 60)
    print(answer)

    print("\nRETRIEVED SOURCE RECORDS")
    print("=" * 60)

    for document in documents:
        metadata = document.metadata
        print(
            f"{metadata.get('record_id')} | "
            f"{metadata.get('source')} | "
            f"{metadata.get('theme')}"
        )

    return answer


if __name__ == "__main__":
    test_question = (
        "What are the main checkout problems customers are reporting, "
        "and what should the product team investigate?"
    )

    answer_product_question(test_question, k=5)
