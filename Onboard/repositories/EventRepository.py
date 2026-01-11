import sqlite3

class EventRepository:  
    def __init__(self, db_path):    
        self._db_path = str(db_path)
    
    def create(self, name: str, type_id: int) -> int:
        conn = sqlite3.connect(self._db_path)
        cursor = conn.cursor()
        
        cursor.execute("INSERT INTO Events (Name, TypeId) VALUES (?, ?)", (name, type_id))
        conn.commit()  
        
        new_id = cursor.lastrowid
        
        conn.close()
        
        return new_id