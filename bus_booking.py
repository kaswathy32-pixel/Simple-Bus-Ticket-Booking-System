import mysql.connector
from datetime import datetime

# ---------- Connect to MySQL ----------
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Aswathy@123",
    database="bus_booking"
)

cursor = db.cursor(buffered=True)

# ---------- Function: Show available buses ----------
def show_available_buses():
    cursor.execute("SELECT bus_id, route, available_seats, price FROM buses")
    rows = cursor.fetchall()

    print("\n--- Available Buses ---")
    for bus_id, route, available_seats, price in rows:
        print(f"Bus ID: {bus_id} | Route: {route} | Seats Left: {available_seats} | Price: Rs.{price}")

# ---------- Function: Book a ticket ----------
def book_ticket(bus_id, passenger_name, phone_number):
    cursor.execute("SELECT available_seats FROM buses WHERE bus_id = %s", (bus_id,))
    result = cursor.fetchone()

    if result is None:
        print("No bus found with that ID.")
        return

    available_seats = result[0]

    if available_seats <= 0:
        print("Sorry, this bus is fully booked.")
        return

    booking_time = datetime.now()
    cursor.execute(
        "INSERT INTO bookings (bus_id, passenger_name, phone_number, booking_time) VALUES (%s, %s, %s, %s)",
        (bus_id, passenger_name, phone_number, booking_time)
    )

    cursor.execute(
        "UPDATE buses SET available_seats = available_seats - 1 WHERE bus_id = %s",
        (bus_id,)
    )

    db.commit()
    print(f"Ticket booked for {passenger_name} on bus {bus_id}!")

# ---------- Connection confirmation ----------
print("Connected to bus_booking database successfully!")

# ---------- Actually run our functions ----------
show_available_buses()
book_ticket(1, "Aswathy", "9876543210")
