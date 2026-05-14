from app.db.database import SessionLocal
from app.db.models import Flight

db = SessionLocal()

flights = [
    Flight(
        flight_no="AI101",
        source="New York",
        destination="London",
        departure_time="2024-07-01T08:00:00",
        arrival_time="2024-07-01T20:00:00",
        status="On Time",
        capacity=200
    ),
    Flight(
        flight_no="BA202",
        source="London",
        destination="Paris",
        departure_time="2024-07-01T09:00:00",
        arrival_time="2024-07-01T10:30:00",
        status="Delayed",
        capacity=150
    ),
    Flight(
        flight_no="DL303",
        source="Paris",
        destination="Rome",
        departure_time="2024-07-01T11:00:00",
        arrival_time="2024-07-01T13:00:00",
        status="Cancelled",
        capacity=180
    ),
    Flight(
        flight_no="UA404",
        source="Rome",
        destination="Berlin",
        departure_time="2024-07-01T14:00:00",
        arrival_time="2024-07-01T16:00:00",
        status="On Time",
        capacity=220
    )
]

db.add_all(flights)
db.commit()
print("Seed data inserted successfully.")
db.close()