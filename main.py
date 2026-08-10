from database import Base, get_db
from fastapi import FastAPI, Depends, status
from schemas import RoomsRequestDTO
from sqlalchemy.orm import Session
import services

app = FastAPI()


@app.get('/')
def test():
    return 'kết nối'

@app.get('/rooms')
def get_rooms(db: Session = Depends(get_db)):
    services.get_rooms(db)

@app.post('rooms ', status_code= status.HTTP_201_CREATED)
def add_rooms(room : RoomsRequestDTO, db: Session = Depends(get_db)):
    services.add_room(room, db)

@app.delete('/room-types/{id}')
def delete_room_types(id, db: Session = Depends(get_db)):
    services.delete_room_types(id, db)