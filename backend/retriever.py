import time

import faiss
import numpy as np
import streamlit as st

from sentence_transformers import SentenceTransformer
from pdf_parser import extract_text
from chunker import create_chunks


@st.cache_resource
def load_embedding_model():
    """Load the embedding model once and reuse it."""

    print("Loading embedding model...")

    model = SentenceTransformer("all-MiniLM-L6-v2")

    print("Embedding model loaded.")

    return model


def build_resume_index(resume_text):
    """
    Build a FAISS index from the supplied resume text.

    This function uses the resume uploaded by the current user,
    rather than a fixed sample PDF path.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("No readable text was found in the resume.")

    start_time = time.perf_counter()

    # Split the uploaded resume into chunks.
    chunks = create_chunks(
        resume_text,
        chunk_size=100,
        overlap=20
    )

    if not chunks:
        raise ValueError("Could not create chunks from the resume.")

    print(f"Created {len(chunks)} resume chunks.")

    # Convert the chunks into embeddings.
    model = load_embedding_model()

    embeddings = model.encode(
        chunks,
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    embeddings = np.asarray(embeddings, dtype=np.float32)

    # Build the FAISS index.
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(dimension)

    index.add(embeddings)

    elapsed = time.perf_counter() - start_time

    print(f"Resume index ready: {len(chunks)} chunks.")
    print(f"Index preparation time: {elapsed:.2f} seconds")

    return chunks, index


def retrieve_from_resume(
    query,
    resume_text,
    k=2,
    threshold=0.4
):
    """
    Retrieve relevant information from a particular resume.

    Parameters:
        query: The user's question.
        resume_text: Text extracted from the uploaded resume.
        k: Maximum number of chunks to retrieve.
        threshold: Minimum similarity score.

    Returns:
        A list of dictionaries containing relevant chunks and scores.
    """

    if not query or not query.strip():
        return []

    if not resume_text or not resume_text.strip():
        return []

    total_start = time.perf_counter()

    # Build an index specifically for this resume.
    chunks, index = build_resume_index(resume_text)

    # Load the embedding model.
    model = load_embedding_model()

    # Convert the question into an embedding.
    embedding_start = time.perf_counter()

    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True,
        show_progress_bar=False
    )

    query_embedding = np.asarray(
        query_embedding,
        dtype=np.float32
    )

    embedding_time = time.perf_counter() - embedding_start

    # Search the FAISS index.
    search_start = time.perf_counter()

    k = min(k, len(chunks))

    scores, indices = index.search(query_embedding, k)

    search_time = time.perf_counter() - search_start

    # Keep only relevant chunks.
    results = []

    for score, chunk_index in zip(scores[0], indices[0]):

        if chunk_index < 0:
            continue

        if float(score) >= threshold:
            results.append(
                {
                    "chunk": chunks[int(chunk_index)],
                    "score": float(score)
                }
            )

    total_time = time.perf_counter() - total_start

    print("\n--- RESUME RETRIEVAL TIMING ---")
    print(f"Question embedding: {embedding_time:.3f} seconds")
    print(f"FAISS search: {search_time:.3f} seconds")
    print(f"Total retrieval: {total_time:.3f} seconds")
    print(f"Relevant chunks found: {len(results)}")

    return results