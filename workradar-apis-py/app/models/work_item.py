from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import Severity


class WorkItem(Base):
    __tablename__ = "work_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    key: Mapped[str] = mapped_column(String(20), unique=True)
    title: Mapped[str] = mapped_column(String(300))
    component: Mapped[str] = mapped_column(String(80))

    owner_id: Mapped[int] = mapped_column(ForeignKey("people.id"))
    reviewer_id: Mapped[int | None] = mapped_column(ForeignKey("people.id"), nullable=True)
    unblocker_id: Mapped[int | None] = mapped_column(ForeignKey("people.id"), nullable=True)

    severity: Mapped[Severity | None] = mapped_column(Enum(Severity), nullable=True)
    attention_reason: Mapped[str | None] = mapped_column(String(300), nullable=True)

    top_work_rank: Mapped[int | None] = mapped_column(nullable=True)
    top_work_reason: Mapped[str | None] = mapped_column(String(300), nullable=True)

    is_blocked: Mapped[bool] = mapped_column(default=False)
    blocked_reason: Mapped[str | None] = mapped_column(String(300), nullable=True)
    blocked_since: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    flag_rule: Mapped[str | None] = mapped_column(String(300), nullable=True)
    due_date: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    ai_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    ai_next_step: Mapped[str | None] = mapped_column(Text, nullable=True)
    ai_generated_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)

    created_at: Mapped[datetime] = mapped_column(DateTime)
    updated_at: Mapped[datetime] = mapped_column(DateTime)

    owner: Mapped["Person"] = relationship(foreign_keys=[owner_id])
    reviewer: Mapped["Person | None"] = relationship(foreign_keys=[reviewer_id])
    unblocker: Mapped["Person | None"] = relationship(foreign_keys=[unblocker_id])

    evidence: Mapped[list["Evidence"]] = relationship(back_populates="work_item", order_by="Evidence.occurred_at")
    affected: Mapped[list["WorkItemAffectedPerson"]] = relationship(back_populates="work_item")


class WorkItemAffectedPerson(Base):
    __tablename__ = "work_item_affected_people"

    id: Mapped[int] = mapped_column(primary_key=True)
    work_item_id: Mapped[int] = mapped_column(ForeignKey("work_items.id"))
    person_id: Mapped[int] = mapped_column(ForeignKey("people.id"))

    work_item: Mapped["WorkItem"] = relationship(back_populates="affected")
    person: Mapped["Person"] = relationship()


from app.models.evidence import Evidence  # noqa: E402
from app.models.person import Person  # noqa: E402
