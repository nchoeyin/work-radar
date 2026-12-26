from datetime import datetime

from sqlalchemy import JSON, DateTime, Enum, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.enums import Source


class Evidence(Base):
    __tablename__ = "evidence"

    id: Mapped[int] = mapped_column(primary_key=True)
    work_item_id: Mapped[int | None] = mapped_column(ForeignKey("work_items.id"), nullable=True)

    source: Mapped[Source] = mapped_column(Enum(Source))
    title: Mapped[str] = mapped_column(String(300))
    excerpt: Mapped[str] = mapped_column(Text)
    author_id: Mapped[int | None] = mapped_column(ForeignKey("people.id"), nullable=True)
    occurred_at: Mapped[datetime] = mapped_column(DateTime)
    url: Mapped[str] = mapped_column(String(500))
    details: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    work_item: Mapped["WorkItem | None"] = relationship(back_populates="evidence")
    author: Mapped["Person | None"] = relationship()


from app.models.person import Person  # noqa: E402
from app.models.work_item import WorkItem  # noqa: E402
