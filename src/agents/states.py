"""State definitions for the LangGraph research workflow.

The ResearchState is the central data structure that flows through every node
in the graph. Each agent reads from and writes to specific fields, enabling
clean hand-offs between the search, scrape, analyze, and synthesis phases.

Uses TypedDict with Annotated reducers so LangGraph properly tracks and
merges state across all nodes in the pipeline.
"""

from __future__ import annotations

import operator
from dataclasses import dataclass
from enum import Enum
from typing import Annotated, Any, TypedDict


class ResearchPhase(str, Enum):
    PLANNING = "planning"
    SEARCHING = "searching"
    SCRAPING = "scraping"
    ANALYZING = "analyzing"
    SYNTHESIZING = "synthesizing"
    COMPLETE = "complete"
    ERROR = "error"


class ResearchDepth(str, Enum):
    QUICK = "quick"           # single search pass, top 3 results
    MODERATE = "moderate"     # 2 hops, top 5 results per hop
    COMPREHENSIVE = "comprehensive"  # up to max_hops, full result set


@dataclass
class SourceDocument:
    """A scraped and processed web document."""
    url: str
    title: str
    content: str
    snippet: str = ""
    relevance_score: float = 0.0
    token_count: int = 0


@dataclass
class SearchResult:
    """Raw search result from the search provider."""
    title: str
    url: str
    snippet: str
    score: float = 0.0


def _replace(a: Any, b: Any) -> Any:
    """Reducer that always takes the latest value."""
    return b


class ResearchState(TypedDict, total=False):
    """Typed state for the research graph.

    Fields with Annotated[..., _replace] use last-write-wins.
    Fields with Annotated[..., operator.add] accumulate across nodes.
    """
    # Input — set once at the start
    query: Annotated[str, _replace]
    depth: Annotated[str, _replace]
    max_hops: Annotated[int, _replace]

    # Workflow tracking
    phase: Annotated[str, _replace]
    current_hop: Annotated[int, _replace]
    sub_queries: Annotated[list, _replace]

    # Search results
    search_results: Annotated[list, _replace]
    visited_urls: Annotated[list, _replace]

    # Scraped content
    documents: Annotated[list, _replace]

    # RAG
    rag_context: Annotated[str, _replace]

    # Output
    report: Annotated[str, _replace]
    citations: Annotated[list, _replace]
    follow_up_questions: Annotated[list, _replace]

    # Errors
    errors: Annotated[list, _replace]


def default_state() -> dict[str, Any]:
    """Create the default initial state for a research run."""
    return {
        "query": "",
        "depth": ResearchDepth.COMPREHENSIVE.value,
        "max_hops": 3,
        "phase": ResearchPhase.PLANNING.value,
        "current_hop": 0,
        "sub_queries": [],
        "search_results": [],
        "visited_urls": [],
        "documents": [],
        "rag_context": "",
        "report": "",
        "citations": [],
        "follow_up_questions": [],
        "errors": [],
    }
