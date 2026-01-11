from pydantic import BaseModel

class CreateEventRequest(BaseModel):
    name: str
    event_type_name: str
