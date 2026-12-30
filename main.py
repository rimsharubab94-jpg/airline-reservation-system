class Passenger:

    def __init__(self, passenger_id, name, age, passport_number, contact):

        self.passenger_id = passenger_id
        self.name = name
        self.age = age
        self.passport_number = passport_number
        self.contact = contact

    def display_details(self):

        print("\n--- Passenger Details ---")
        print("Passenger ID:", self.passenger_id)
        print("Name:", self.name)
        print("Age:", self.age)
        print("Passport Number:", self.passport_number)
        print("Contact:", self.contact)


# Creating Object
name = input("Enter your name: ")
age = input("Enter your age: ")
passport = input("Enter your passport number: ")
contact = input("Enter your contact number: ")

p1 = Passenger(101, name, age, passport, contact)

# Calling Method
p1.display_details()


class Flight:

    def __init__(self, flight_number, source, destination, seats):
        self.flight_number = flight_number
        self.source = source
        self.destination = destination
        self.seats = seats

    def display_flight(self):
        print("\n--- Flight Details ---")
        print("Flight Number:", self.flight_number)
        print("From:", self.source)
        print("To:", self.destination)
        print("Available Seats:", self.seats)


f1 = Flight("PK301", "Lahore", "Karachi", 50)
f1.display_flight()


class Booking:

    def __init__(self, booking_id, passenger, flight):
        self.booking_id = booking_id
        self.passenger = passenger
        self.flight = flight

    def book_ticket(self):
        if self.flight.seats > 0:
            self.flight.seats -= 1
            print("\n--- Booking Confirmed ---")
            print("Booking ID:", self.booking_id)
            print("Passenger:", self.passenger.name)
            print("Flight:", self.flight.flight_number)
            print("Remaining Seats:", self.flight.seats)
        else:
            print("Sorry, no seats available.")


    def cancel_ticket(self):
        self.flight.seats += 1
        print("\n--- Booking Cancelled ---")
        print("Booking ID:", self.booking_id)
        print("Available Seats:", self.flight.seats)


b1 = Booking("B001", p1, f1)

booked = False

while True:
    print("\n===== Airline Reservation System =====")
    print("1. View Flight")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        f1.display_flight()
    elif choice == "2":
        if booked:
            print("Ticket is already booked.")
        elif f1.seats > 0:
            b1.book_ticket()
            booked = True
        else:
            b1.book_ticket()
    elif choice == "3":
        if booked:
            b1.cancel_ticket()
            booked = False
        else:
            print("No booking to cancel.")
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice.")