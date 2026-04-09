"""Embedding function factory for the RAG pipeline.

Uses HuggingFace sentence-transformers for fully local, free embeddings.
No API key required — the model runs on your machine.
"""

from __future__ import annotations

from functools import lru_cache

from langchain_huggingface import HuggingFaceEmbeddings

from src.config import settings
from src.utils import get_logger

logger = get_logger(__name__)


@lru_cache(maxsize=1)
def get_embedding_function() -> HuggingFaceEmbeddings:
    """Create and cache the HuggingFace embedding function.

    Uses lru_cache to ensure a single embedding instance is reused
    across the application, avoiding redundant model loading.

    Returns:
        Configured HuggingFaceEmbeddings instance.
    """
    logger.info("Loading local embedding model: %s", settings.embedding_model)

    embeddings = HuggingFaceEmbeddings(
        model_name=settings.embedding_model,
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True},
    )

    logger.info("Embedding model loaded successfully")
    return embeddings
