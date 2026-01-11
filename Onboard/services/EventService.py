class EventService:  
    def __init__(self, event_repository, event_type_repository):    
        self._event_repository = event_repository    
        self._event_type_repository = event_type_repository

    def create_event(self, name: str, event_type_name: str) -> int:
        type_id = self._event_type_repository.get_id_by_name(event_type_name)
        
        event_id = self._event_repository.create(name, type_id)
        return event_id