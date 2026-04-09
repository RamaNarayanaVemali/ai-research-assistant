"""Middleware components for the FastAPI application."""

from src.api.middleware.cors import setup_cors

__all__ = ["setup_cors"]
