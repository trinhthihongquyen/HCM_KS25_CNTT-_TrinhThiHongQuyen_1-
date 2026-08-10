from database import Base
from sqlalchemy import String, Column, Integer, Float, ForeignKey
from pydantic import Field
from sqlalchemy.orm import relationship

class Room_types(Base):
    __tablename__ = 'room_types'
    id = Column(Integer, primary_key= True, autoincrement= True)
    name = Column(String, unique= True, nullable= False)
    room = relationship('Rooms', back_populates= 'room_type')

class Rooms(Base):
    __tablename__= 'rooms'
    id = Column(Integer, primary_key= True, autoincrement= True)
    room_no = Column(String, unique= True, nullable= False) 
    price = Column(Float, nullable= False)
    room_type_id = Column(Integer, ForeignKey('Room_types.id'))
    room_type = relationship('Room_types', back_populates= 'room')