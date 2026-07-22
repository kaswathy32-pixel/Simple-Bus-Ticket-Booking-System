import tkinter as tk
from tkinter import messagebox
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

    output_box.delete("1.0", tk.END)  # Clear old text first
    output_box.insert(tk.END, "--- Available Buses ---\n")
    for bus_id, route, available_seats, price in rows:
        output_box.insert(tk.END, f"Bus ID: {bus_id} | {route} | Seats Left: {available_seats} | Rs.{price}\n")

# ---------- Function: Book a ticket ----------
def book_ticket():
    bus_id = entry_bus_id.get()
    passenger_name = entry_name.get()
    phone_number = entry_phone.get()

    if bus_id == "" or passenger_name == "" or phone_number == "":
        messagebox.showwarning("Missing Info", "Please fill in all fields.")
        return

    cursor.execute("SELECT available_seats FROM buses WHERE bus_id = %s", (bus_id,))
    result = cursor.fetchone()

    if result is None:
        messagebox.showerror("Error", "No bus found with that ID.")
        return

    available_seats = result[0]

    if available_seats <= 0:
        messagebox.showinfo("Fully Booked", "Sorry, this bus is fully booked.")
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

    messagebox.showinfo("Success", f"Ticket booked for {passenger_name}!")

    # Clear input boxes after booking
    entry_bus_id.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    entry_phone.delete(0, tk.END)

    show_available_buses()  # Refresh the bus list to show updated seats

# ---------- Build the window ----------
window = tk.Tk()
window.title("Bus Ticket Booking System")
window.geometry("450x500")

label_title = tk.Label(window, text="Bus Ticket Booking", font=("Arial", 16, "bold"))
label_title.pack(pady=10)

btn_show = tk.Button(window, text="Show Available Buses", command=show_available_buses, bg="lightblue")
btn_show.pack(pady=5)

output_box = tk.Text(window, height=8, width=50)
output_box.pack(pady=10)

label_bus_id = tk.Label(window, text="Enter Bus ID:")
label_bus_id.pack()
entry_bus_id = tk.Entry(window, width=30)
entry_bus_id.pack(pady=5)

label_name = tk.Label(window, text="Enter Passenger Name:")
label_name.pack()
entry_name = tk.Entry(window, width=30)
entry_name.pack(pady=5)

label_phone = tk.Label(window, text="Enter Phone Number:")
label_phone.pack()
entry_phone = tk.Entry(window, width=30)
entry_phone.pack(pady=5)

btn_book = tk.Button(window, text="Book Ticket", command=book_ticket, bg="lightgreen")
btn_book.pack(pady=10)

window.mainloop()