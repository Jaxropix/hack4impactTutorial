import sqlite3
from pathlib import Path

class EventTypeRepository:  
    def __init__(self, db_path: Path):    
        self._db_path = str(db_path)

    def get_id_by_name(self, type_name: str) -> int:
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        
        print(f"Searching for: '{type_name}'")  # Add this line
        print(f"Database path: {self._db_path}")  # Add this line
        
        cursor.execute("SELECT Id FROM EventTypes WHERE Type = ?", (type_name,))
        result = cursor.fetchone()
        
        print(f"Result: {result}")  # Add this line
        
        conn.close()
        
        if result is None:
            raise ValueError(f"Event type '{type_name}' not found")
        
        return result[0]