from pydantic import BaseModel

class RoomsRequestDTO(BaseModel):
    room_no: str
    price: float
    room_type_id: int
