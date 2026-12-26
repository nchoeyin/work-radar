from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field
from pydantic.alias_generators import to_camel


class CamelModel(BaseModel):
    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True, from_attributes=True)


class PersonOut(CamelModel):
    id: int
    name: str
    role: str
    initials: str = Field(description="Short initials shown in avatar circles, e.g. 'MG'.")


class SourceLinkOut(CamelModel):
    source: str = Field(description="One of: jira, github, slack, email.")
    label: str = Field(description="Display label for the source, e.g. 'GitHub'.")
    url: str = Field(description="Link to the most recent record for this source on the item.")


class AiContentOut(CamelModel):
    text: str | None = Field(default=None, description="The generated text, or null if unavailable.")
    generated_at: datetime | None = Field(default=None, description="When this text was generated (UTC).")
    available: bool = Field(description="False if generation failed; see errorMessage for why.")
    error_message: str | None = Field(default=None, description="Reason generation failed, if available is false.")
