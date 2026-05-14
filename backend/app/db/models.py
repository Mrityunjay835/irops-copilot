from sqlalchemy import Column, Integer, String, Text

from app.db.database import Base

class Flight(Base):
    __tablename__ = "flights"

    id = Column(Integer, primary_key=True, index=True)
    flight_no = Column(String, index=True)
    
    source = Column(String)
    destination = Column(String)

    departure_time = Column(String)
    arrival_time = Column(String)

    status = Column(String)
    capacity = Column(Integer)