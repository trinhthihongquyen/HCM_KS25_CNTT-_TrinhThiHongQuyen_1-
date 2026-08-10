from database import get_db
from schemas import RoomsRequestDTO
from models import Rooms, Room_types 
from sqlalchemy.orm import Session
from typing import Any
from fastapi import HTTPException, status

def response(sst_code, error: Any, message, data: Any):
    return {
        "statusCode": sst_code, 
        "error": error, 
        "message": message, 
        "data": data
    }

def get_rooms(db: Session):
    result = db.query(Rooms).all()
    if result:
        return response(status.HTTP_200_OK, None, 'Lấy thành công', result)
    raise HTTPException(
        status_code= status.HTTP_404_NOT_FOUND,
        detail=response(status.HTTP_404_NOT_FOUND, 'Không tìm thấy', 'Không tìm thấy', None)
    )

def add_room(room: RoomsRequestDTO, db: Session):
    new_rooms = Rooms(
        room_no = room.room_no,
        price = room.price,
        room_type_id = room.room_type_id
    )

    try:
        db.add(new_rooms)
        db.commit()
        db.refresh(new_rooms)
    except Exception as e:
        raise HTTPException(
            status_code= status.HTTP_400_BAD_REQUEST,
            detail= 'Thêm phòng không thành công'
        )

def delete_room_types(id, db: Session):
    room = db.query(Room_types).filter(Room_types['id'] == id).first()
    db.delete(room)
    db.commit()

