import streamlit as st


class Passenger:
    def __init__(self, name, age, passport, contact):
        self.name = name
        self.age = age
        self.passport = passport
        self.contact = contact


class Flight:
    def __init__(self, number, source, destination, seats):
        self.number = number
        self.source = source
        self.destination = destination
        self.seats = seats


class Booking:
    def __init__(self, booking_id, passenger, flight):
        self.booking_id = booking_id
        self.passenger = passenger
        self.flight = flight


if "booking" not in st.session_state:
    st.session_state.booking = None

flight = Flight("PK301", "Lahore", "Karachi", 50)
if st.session_state.booking:
    flight.seats -= 1

st.title("Airline Reservation System")
st.write(f"Flight {flight.number}: {flight.source} to {flight.destination}")
st.write("Available Seats:", flight.seats)

name = st.text_input("Name")
age = st.number_input("Age", 1, 120, 20)
passport = st.text_input("Passport Number")
contact = st.text_input("Contact Number")

if st.button("Book Ticket"):
    if st.session_state.booking:
        st.warning("Ticket is already booked.")
    elif name and passport and contact:
        passenger = Passenger(name, age, passport, contact)
        st.session_state.booking = Booking("B001", passenger, flight)
        st.rerun()
    else:
        st.error("Please fill all fields.")

if st.session_state.booking:
    b = st.session_state.booking
    st.success(f"Booking {b.booking_id} confirmed for {b.passenger.name}")
    if st.button("Cancel Ticket"):
        st.session_state.booking = None
        st.rerun()