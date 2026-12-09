"""Pydantic models the LLM must fill in (structured output) + KB chunk type."""

from typing import Literal

from pydantic import BaseModel, Field

Category = Literal["billing", "technical", "account", "general", "complaint", "other"]
Urgency = Literal["low", "medium", "high"]

# Categories the KB can plausibly answer. Everything else goes straight to a human.
AUTO_CATEGORIES: set[str] = {"billing", "technical", "account", "general"}


class Classification(BaseModel):
    category: Category
    urgency: Urgency
    reasoning: str = Field(description="One sentence explaining the choice")


class DraftAnswer(BaseModel):
    answer: str = Field(description="Reply to the customer, grounded ONLY in the KB excerpts")
    confidence: float = Field(ge=0, le=1, description="How well the KB covers the question")
    sources: list[str] = Field(default_factory=list, description="KB chunk titles used")


class KBChunk(BaseModel):
    source: str  # file name
    title: str  # the "## heading"
    text: str
