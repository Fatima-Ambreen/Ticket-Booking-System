import json
from tkinter import *
from tkinter import messagebox, font

# ─────────────────── Ticket Classes ───────────────────

class Ticket:
    def __init__(self, name, availability, quantity):
        self.name = name
        self.availability = availability
        self.quantity = quantity

    def is_available(self):
        return self.availability == "available" and self.quantity > 0

    def to_dict(self):
        pass


# Movie Ticket class
class MovieTickets(Ticket):
    def __init__(self, movie_name, movie_time, availability, quantity):
        super().__init__(movie_name, availability, quantity)
        self.movie_time = movie_time

    def to_dict(self):
        return {
            "type": "movie",
            "movie_name": self.name,
            "movie_time": self.movie_time,
            "availability": self.availability,
            "quantity": self.quantity
        }

    @staticmethod
    def from_dict(data):
        return MovieTickets(data["movie_name"], data["movie_time"], data["availability"], data["quantity"])


# Flight Ticket class
class FlightTickets(Ticket):
    def __init__(self, flight_destination, flight_time, availability, quantity):
        super().__init__(flight_destination, availability, quantity)
        self.flight_time = flight_time

    def to_dict(self):
        return {
            "type": "flight",
            "flight_destination": self.name,
            "flight_time": self.flight_time,
            "availability": self.availability,
            "quantity": self.quantity
        }

    @staticmethod
    def from_dict(data):
        return FlightTickets(data["flight_destination"], data["flight_time"], data["availability"], data["quantity"])


# Concert Ticket class
class ConcertTickets(Ticket):
    def __init__(self, concert_location, singer_name, availability, quantity):
        super().__init__(concert_location, availability, quantity)
        self.singer_name = singer_name

    def to_dict(self):
        return {
            "type": "concert",
            "concert_location": self.name,
            "singer_name": self.singer_name,
            "availability": self.availability,
            "quantity": self.quantity
        }

    @staticmethod
    def from_dict(data):
        return ConcertTickets(data["concert_location"], data["singer_name"], data["availability"], data["quantity"])


# Museum Ticket class
class MuseumTickets(Ticket):
    def __init__(self, section, price, availability, quantity):
        super().__init__(section, availability, quantity)
        self.price = price

    def to_dict(self):
        return {
            "type": "museum",
            "section": self.name,
            "price": self.price,
            "availability": self.availability,
            "quantity": self.quantity
        }

    @staticmethod
    def from_dict(data):
        return MuseumTickets(data["section"], data["price"], data["availability"], data["quantity"])


# ─────────────────── Helper Functions ───────────────────

# Function to load tickets from JSON
def load_tickets(filename):
    try:
        with open(filename, "r") as f:
            data = json.load(f)
            tickets = []
            for item in data:
                if item["type"] == "movie":
                    tickets.append(MovieTickets.from_dict(item))
                elif item["type"] == "flight":
                    tickets.append(FlightTickets.from_dict(item))
                elif item["type"] == "concert":
                    tickets.append(ConcertTickets.from_dict(item))
                elif item["type"] == "museum":
                    tickets.append(MuseumTickets.from_dict(item))
            return tickets
    except FileNotFoundError:
        return []


# Function to save tickets to JSON
def save_tickets(filename, tickets):
    with open(filename, "w") as f:
        json.dump([t.to_dict() for t in tickets], f, indent=4)


# ─────────────────── GUI Setup ───────────────────

# Create the main window
root = Tk()
root.title("EasyBook - Ticket Booking")
root.geometry("600x600")
root.configure(bg="#2e3b47")  # Dark background color

# Custom font styles
title_font = font.Font(family="Helvetica", size=16, weight="bold")
button_font = font.Font(family="Helvetica", size=12)

# Load tickets from JSON files
movie_tickets = load_tickets("movie_tickets.json")
flight_tickets = load_tickets("flight_tickets.json")
concert_tickets = load_tickets("concert_tickets.json")
museum_tickets = load_tickets("museum_tickets.json")

# ─────────────────── Main Menu ───────────────────

# Welcome message
welcome_label = Label(root, text="Welcome to EasyBook 🎟️", font=title_font, bg="#2e3b47", fg="white")
welcome_label.pack(pady=40)


# Function to open ticket selection window
def open_ticket_selection_window(ticket_type):
    ticket_window = Toplevel(root)
    ticket_window.title(f"{ticket_type} Ticket Booking")
    ticket_window.geometry("400x400")
    ticket_window.configure(bg="#f0f0f0")

    ticket_listbox = Listbox(ticket_window, height=10, width=40, font=("Helvetica", 12), selectmode=SINGLE)
    ticket_listbox.pack(pady=20)

    if ticket_type == "Movie":
        tickets = movie_tickets
    elif ticket_type == "Flight":
        tickets = flight_tickets
    elif ticket_type == "Concert":
        tickets = concert_tickets
    elif ticket_type == "Museum":
        tickets = museum_tickets

    # Populate the Listbox with available tickets
    for i, ticket in enumerate(tickets, 1):
        ticket_listbox.insert(END, f"{i}. {ticket.name} - {ticket.availability} ({ticket.quantity} available)")

    # Booking button
    def book_ticket():
        selected_index = ticket_listbox.curselection()
        if selected_index:
            ticket = tickets[selected_index[0]]
            if ticket.is_available():
                ticket.quantity -= 1
                save_tickets(f"{ticket_type.lower()}_tickets.json", tickets)
                messagebox.showinfo("Booking Successful", f"You've successfully booked: {ticket.name}!")
                ticket_listbox.delete(selected_index)
                ticket_listbox.insert(selected_index, f"{ticket.name} - {ticket.availability} ({ticket.quantity} available)")
            else:
                messagebox.showwarning("Not Available", f"Sorry, {ticket.name} is not available.")
        else:
            messagebox.showwarning("Selection Error", "Please select a ticket first.")

    book_button = Button(ticket_window, text="Book Ticket", font=button_font, bg="#4CAF50", fg="white", command=book_ticket)
    book_button.pack(pady=20)


# Function to choose ticket type
def choose_ticket_type():
    choose_window = Toplevel(root)
    choose_window.title("Choose Ticket Type")
    choose_window.geometry("300x300")
    choose_window.configure(bg="#f0f0f0")

    def open_movie_window():
        open_ticket_selection_window("Movie")

    def open_flight_window():
        open_ticket_selection_window("Flight")

    def open_concert_window():
        open_ticket_selection_window("Concert")

    def open_museum_window():
        open_ticket_selection_window("Museum")

    movie_button = Button(choose_window, text="Book Movie Tickets", font=button_font, bg="#4CAF50", fg="white", command=open_movie_window)
    movie_button.pack(pady=10)

    flight_button = Button(choose_window, text="Book Flight Tickets", font=button_font, bg="#4CAF50", fg="white", command=open_flight_window)
    flight_button.pack(pady=10)

    concert_button = Button(choose_window, text="Book Concert Tickets", font=button_font, bg="#4CAF50", fg="white", command=open_concert_window)
    concert_button.pack(pady=10)

    museum_button = Button(choose_window, text="Book Museum Tickets", font=button_font, bg="#4CAF50", fg="white", command=open_museum_window)
    museum_button.pack(pady=10)


# Button for selecting ticket type
select_ticket_button = Button(root, text="Select Ticket Type", font=button_font, bg="#4CAF50", fg="white", command=choose_ticket_type)
select_ticket_button.pack(pady=20)


# ─────────────────── Running the GUI ───────────────────

root.mainloop()

