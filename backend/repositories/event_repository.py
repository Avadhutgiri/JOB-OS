from collections.abc import Sequence

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.models.event import Event
from backend.repositories.base import Repository
from backend.schemas.event import EventCreate


class EventRepository(Repository[Event]):
    def __init__(self, session: AsyncSession) -> None:
        super().__init__(session)

    async def create(self, payload: EventCreate) -> Event:
        event_data = payload.model_dump(mode="json")
        event = Event(
            event_type=event_data["event_type"],
            entity_type=event_data["entity_type"],
            entity_id=str(event_data["entity_id"]),
            meta=event_data["metadata"],
            timestamp=event_data["timestamp"],
        )
        self.session.add(event)
        await self.session.flush()
        return event

    async def list(self) -> Sequence[Event]:
        result = await self.session.execute(select(Event).order_by(Event.timestamp.desc()))
        return result.scalars().all()
