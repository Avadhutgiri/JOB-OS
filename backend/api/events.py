from fastapi import APIRouter, Depends, status

from backend.api.deps import get_event_service
from backend.schemas.event import EventCreate, EventRead
from backend.services.event_service import EventService

router = APIRouter(prefix="/events", tags=["events"])


@router.post("", response_model=EventRead, status_code=status.HTTP_201_CREATED)
async def create_event(payload: EventCreate, service: EventService = Depends(get_event_service)) -> EventRead:
    return await service.create_event(payload)


@router.get("", response_model=list[EventRead])
async def list_events(service: EventService = Depends(get_event_service)) -> list[EventRead]:
    return list(await service.list_events())
