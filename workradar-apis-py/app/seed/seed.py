from sqlalchemy.orm import Session

from app.models.activity import ActivityEvent
from app.models.enums import Severity, Source, SyncState
from app.models.evidence import Evidence
from app.models.person import Person
from app.models.sync_status import SyncStatus
from app.models.work_item import WorkItem, WorkItemAffectedPerson
from app.seed.data import EXTRA_ACTIVITY, EXTRA_SOURCE_RECORDS, PEOPLE, SYNC_SOURCES, WORK_ITEMS, hours_ago


def seed_if_empty(db: Session) -> None:
    if db.query(Person).first() is not None:
        return

    people_by_key: dict[str, Person] = {}
    for entry in PEOPLE:
        person = Person(name=entry["name"], role=entry["role"], email=entry["email"], initials=entry["initials"])
        db.add(person)
        people_by_key[entry["key"]] = person
    db.flush()

    for item in WORK_ITEMS:
        work_item = WorkItem(
            key=item["key"],
            title=item["title"],
            component=item["component"],
            owner_id=people_by_key[item["owner"]].id,
            reviewer_id=people_by_key[item["reviewer"]].id if item["reviewer"] else None,
            unblocker_id=people_by_key[item["unblocker"]].id if item["unblocker"] else None,
            severity=Severity(item["severity"]) if item["severity"] else None,
            attention_reason=item["attention_reason"],
            top_work_rank=item["top_work_rank"],
            top_work_reason=item["top_work_reason"],
            is_blocked=item["is_blocked"],
            blocked_reason=item["blocked_reason"],
            blocked_since=hours_ago(item["blocked_since_hours"]) if item["blocked_since_hours"] else None,
            flag_rule=item["flag_rule"],
            due_date=hours_ago(item["due_hours"]) if item["due_hours"] else None,
            created_at=hours_ago(item["created_hours"]),
            updated_at=hours_ago(min(item["created_hours"], 2)),
        )
        db.add(work_item)
        db.flush()

        for person_key in item["affected"]:
            db.add(WorkItemAffectedPerson(work_item_id=work_item.id, person_id=people_by_key[person_key].id))

        for evidence in item["evidence"]:
            author_key = evidence["author"]
            db.add(
                Evidence(
                    work_item_id=work_item.id,
                    source=Source(evidence["source"]),
                    title=evidence["title"],
                    excerpt=evidence["excerpt"],
                    author_id=people_by_key[author_key].id if author_key else None,
                    occurred_at=hours_ago(evidence["hours_ago"]),
                    url=evidence["url"],
                    details=evidence["details"],
                )
            )
            db.add(
                ActivityEvent(
                    work_item_id=work_item.id,
                    actor_id=people_by_key[author_key].id if author_key else people_by_key[item["owner"]].id,
                    source=Source(evidence["source"]),
                    description=evidence["title"],
                    url=evidence["url"],
                    occurred_at=hours_ago(evidence["hours_ago"]),
                )
            )

    for record in EXTRA_SOURCE_RECORDS:
        author_key = record["author"]
        db.add(
            Evidence(
                work_item_id=None,
                source=Source(record["source"]),
                title=record["title"],
                excerpt=record["excerpt"],
                author_id=people_by_key[author_key].id if author_key else None,
                occurred_at=hours_ago(record["hours_ago"]),
                url=record["url"],
                details=record["details"],
            )
        )

    for source, author_key, description, occurred_hours, url in EXTRA_ACTIVITY:
        db.add(
            ActivityEvent(
                work_item_id=None,
                actor_id=people_by_key[author_key].id,
                source=Source(source),
                description=description,
                url=url,
                occurred_at=hours_ago(occurred_hours),
            )
        )

    for source in SYNC_SOURCES:
        db.add(
            SyncStatus(
                source=Source(source),
                status=SyncState.ok,
                last_synced_at=hours_ago(0.05),
                error_message=None,
            )
        )

    db.commit()
