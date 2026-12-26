from datetime import datetime

from pydantic import Field

from app.schemas.common import CamelModel, PersonOut


class SearchResultOut(CamelModel):
    id: int
    source: str
    title: str
    author: PersonOut | None = None
    occurred_at: datetime
    url: str
    snippet: str
    work_item_id: int | None = None


class SearchCountsOut(CamelModel):
    all: int = Field(description="Total matches, independent of the `sources` filter.")
    jira: int
    github: int
    slack: int
    email: int


class SearchOut(CamelModel):
    query: str
    answer: str | None = Field(default=None, description="AI-generated answer grounded in `results`.")
    answer_available: bool = Field(description="False if AI answer generation failed.")
    answer_error_message: str | None = None
    counts: SearchCountsOut
    results: list[SearchResultOut] = Field(description="Filtered by `sources` if it was provided.")
