from datetime import datetime

from sqlalchemy import DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import Source


class ActivityEvent(Base):
    __tablename__ = "activity_events"

    id: Mapped[int] = mapped_column(primary_key=True)
    work_item_id: Mapped[int | None] = mapped_column(ForeignKey("work_items.id"), nullable=True)
    actor_id: Mapped[int] = mapped_column(ForeignKey("people.id"))

    source: Mapped[Source] = mapped_column(Enum(Source))
    description: Mapped[str] = mapped_column(Text)
    url: Mapped[str] = mapped_column(String(500))
    occurred_at: Mapped[datetime] = mapped_column(DateTime)

    actor: Mapped["Person"] = relationship()
    work_item: Mapped["WorkItem | None"] = relationship()


from app.models.person import Person  # noqa: E402
from app.models.work_item import WorkItem  # noqa: E402
