from datetime import datetime

from sqlalchemy import DateTime, Enum, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base
from app.models.enums import Source, SyncState


class SyncStatus(Base):
    __tablename__ = "sync_statuses"

    id: Mapped[int] = mapped_column(primary_key=True)
    source: Mapped[Source] = mapped_column(Enum(Source), unique=True)
    status: Mapped[SyncState] = mapped_column(Enum(SyncState))
    last_synced_at: Mapped[datetime] = mapped_column(DateTime)
    error_message: Mapped[str | None] = mapped_column(String(300), nullable=True)
