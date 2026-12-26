"""Deterministic stand-ins for the AI-generated content in the UX spec.

No network calls and no API key required: every "AI" panel in the app is produced by these
templates from the actual sample data, so the text is always grounded and always available.
"""

from app.models.evidence import Evidence
from app.models.work_item import WorkItem


class AiUnavailableError(Exception):
    def __init__(self, message: str):
        self.message = message
        super().__init__(message)


def _join_sources(sources: list[str]) -> str:
    unique = sorted(set(sources))
    if len(unique) <= 1:
        return unique[0] if unique else "no sources"
    if len(unique) == 2:
        return f"{unique[0]} and {unique[1]}"
    return ", ".join(unique[:-1]) + f", and {unique[-1]}"


def _strip_period(text: str) -> str:
    return text.rstrip().rstrip(".")


def generate_daily_briefing(needs_attention: list[WorkItem], blocked: list[WorkItem], top_work: list[WorkItem]) -> str:
    if top_work:
        lead = top_work[0]
        reason = _strip_period(lead.top_work_reason or lead.attention_reason or "today's top priority")
        sentence1 = f'Start with {lead.key} ("{lead.title}"), owned by {lead.owner.name} — {reason}'
    elif needs_attention:
        lead = needs_attention[0]
        sentence1 = f'Start with {lead.key} ("{lead.title}"), owned by {lead.owner.name}: {_strip_period(lead.attention_reason)}'
    else:
        sentence1 = "Nothing is flagged right now, so today is a good day to work through planned sprint items"

    if blocked:
        parts = [f"{item.owner.name} on {item.key} ({_strip_period(item.blocked_reason)})" for item in blocked[:2]]
        sentence2 = "Blocked: " + "; ".join(parts)
        if len(blocked) > 2:
            sentence2 += f"; and {len(blocked) - 2} more"
    else:
        sentence2 = "No one on the team is currently blocked"

    lead_id = top_work[0].id if top_work else None
    remaining = [item for item in needs_attention if item.id != lead_id]
    if remaining:
        keys = ", ".join(item.key for item in remaining[:3])
        sentence3 = f"Also keep an eye on {keys}, which still need attention today"
    else:
        sentence3 = "Everything else is tracking normally"

    return f"{sentence1}. {sentence2}. {sentence3}."


def generate_item_summary(item: WorkItem) -> tuple[str, str]:
    state_bits = []
    if item.severity:
        state_bits.append(f"a {item.severity.value}-severity item")
    if item.is_blocked:
        state_bits.append(f"blocked — {_strip_period(item.blocked_reason)}")
    elif item.attention_reason:
        state_bits.append(_strip_period(item.attention_reason))
    elif item.top_work_reason:
        state_bits.append(_strip_period(item.top_work_reason))

    evidence_count = len(item.evidence)
    source_text = _join_sources([e.source.value for e in item.evidence])

    state_text = "; ".join(state_bits) if state_bits else "No immediate risk is flagged"
    state_text = state_text[0].upper() + state_text[1:]
    summary = (
        f'{item.key} ("{item.title}") is owned by {item.owner.name}. {state_text}. '
        f"There {'is' if evidence_count == 1 else 'are'} {evidence_count} "
        f"record{'' if evidence_count == 1 else 's'} of activity across {source_text}."
    )

    if item.is_blocked and item.unblocker:
        next_step = f"Follow up with {item.unblocker.name} to clear this blocker."
    elif item.is_blocked:
        next_step = "Check in on the external dependency blocking this."
    elif item.reviewer:
        next_step = f"Confirm {item.reviewer.name} has what they need to review."
    else:
        next_step = f"Check in with {item.owner.name} on progress."

    return summary, next_step


def generate_search_answer(query: str, results: list[Evidence]) -> str:
    if not results:
        return f'No matching records found for "{query}".'

    source_text = _join_sources([e.source.value for e in results])
    top = results[0]
    return (
        f'Found {len(results)} record{"" if len(results) == 1 else "s"} mentioning "{query}" '
        f"across {source_text}. Most recent: \"{top.title}\" ({top.source.value})."
    )
