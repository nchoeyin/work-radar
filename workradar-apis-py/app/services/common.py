from datetime import datetime

from app.models.evidence import Evidence
from app.models.person import Person
from app.schemas.common import PersonOut, SourceLinkOut
from app.schemas.evidence import EmailDetail, EvidenceOut, GithubDetail, JiraDetail, SlackDetail, SlackReaction

SOURCE_LABELS = {"jira": "Jira", "github": "GitHub", "slack": "Slack", "email": "Email"}

_DETAIL_BUILDERS = {
    "jira": lambda d: JiraDetail.model_validate(d),
    "github": lambda d: GithubDetail.model_validate(d),
    "slack": lambda d: SlackDetail(
        channel=d["channel"],
        thread_reply_count=d["thread_reply_count"],
        reactions=[SlackReaction(emoji=emoji, count=count) for emoji, count in d["reactions"].items()],
    ),
    "email": lambda d: EmailDetail.model_validate(d),
}


def age_hours(dt: datetime) -> float:
    return round((datetime.utcnow() - dt).total_seconds() / 3600, 1)


def person_out(person: Person | None) -> PersonOut | None:
    if person is None:
        return None
    return PersonOut.model_validate(person)


def evidence_out(evidence: Evidence) -> EvidenceOut:
    details = None
    if evidence.details is not None:
        builder = _DETAIL_BUILDERS.get(evidence.source.value)
        details = builder(evidence.details) if builder else None
    return EvidenceOut(
        id=evidence.id,
        source=evidence.source.value,
        title=evidence.title,
        excerpt=evidence.excerpt,
        author=person_out(evidence.author),
        occurred_at=evidence.occurred_at,
        url=evidence.url,
        work_item_id=evidence.work_item_id,
        details=details,
    )


def build_source_links(evidence: list[Evidence]) -> list[SourceLinkOut]:
    latest_by_source: dict[str, Evidence] = {}
    for item in evidence:
        source = item.source.value
        current = latest_by_source.get(source)
        if current is None or item.occurred_at > current.occurred_at:
            latest_by_source[source] = item
    ordered_sources = ["jira", "github", "slack", "email"]
    return [
        SourceLinkOut(source=source, label=SOURCE_LABELS[source], url=latest_by_source[source].url)
        for source in ordered_sources
        if source in latest_by_source
    ]
