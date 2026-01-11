from fastapi import APIRouter
from schemas.CreateEventRequest import CreateEventRequest
from schemas.CreateEventResponse import CreateEventReponse
from services.EventService import EventService
from repositories.EventRepository import EventRepository
from repositories.EventTypeRepository import EventTypeRepository
from config import DB_PATH

event_repo = EventRepository(DB_PATH)
event_type_repo = EventTypeRepository(DB_PATH)

event_service = EventService(event_repo, event_type_repo)

router = APIRouter(prefix="/events")

@router.post("/", response_model=CreateEventReponse)
async def create_event(request: CreateEventRequest):
    event_id = event_service.create_event(
        name=request.name,
        event_type_name=request.event_type_name
    )
    return CreateEventReponse(id=event_id)