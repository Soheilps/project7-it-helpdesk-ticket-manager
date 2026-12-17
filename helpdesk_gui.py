# Import required libraries
import customtkinter as ctk
import csv

# Store support tickets and define the CSV file
tickets = []
FILE_NAME = "tickets.csv"

# Add a new support ticket from the GUI
def add_ticket():
    name = name_entry.get().strip()
    issue = issue_entry.get().strip()
    priority = priority_menu.get()

    if not name or not issue:
        print("Please fill in all fields!")
        return

    tickets = {
        "id": len(tickets) + 1,
        "name": name,
        "issue": issue,
        "priority": priority,
        "status": "open"
    }

    tickets.append(ticket)
    save_tickets()

    print("Ticket added successfully!")

# Save support tickets to the CSV file
def save_tickets():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["id", "name", "issue", "priority", "status"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(tickets)

# Load existing support tickets from the CSV file
def load_tickets():
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["id"] = int(row["id"])
                tickets.append(row)

    except FileNotFoundError:
        pass

# Display all support tickets in the GUI
def display_tickets():
    ticket_table.delete("1.0", "end")

    for ticket in tickets:
        ticket_info = (
            f"ID: {ticket['id']} | "
            f"Customer: {ticket['name']} | "
            f"Issue: {ticket['issue']} | "
            f"Priority: {ticket['priority']} | "
            f"Status: {ticket['status']}\n"
        )

        ticket_table.insert("end", ticket_info) 

# Search tickets by customer name
def search_tickets_gui():
    query = search_entry.get().strip().lower()

    ticket_table.delete("1.0", "end")

    found = False

    for ticket in tickets:
        if query in ticket["name"].lower():
            ticket_info = (
                f"ID: {ticket['id']} | "
                f"Customer: {ticket['name']} | "
                f"Issue: {ticket['issue']} | "
                f"Priority: {ticket['priority']} | "
                f"Status: {ticket['status']}\n"
            )

            ticket_table.insert("end", ticket_info)
            found = True

    if not found:
        ticket_table.insert("end", "No matching tickets found.")   

# Add a new support ticket
def add_ticket():
    name = name_entry.get().strip()
    issue = issue_entry.get().strip()
    priority = priority_menu.get()

    if not name or not issue:
        print("Please fill in all fields!")
        return

    ticket = {
        "id": len(tickets) + 1,
        "name": name,
        "issue": issue,
        "priority":priority,
        "status": "open"
    }

    tickets.append(ticket)
    # Save the new ticket and confirm success
    save_tickets()

    # Refresh the ticket table
    display_tickets()

    print("Ticket added successfully!")

#Configure the application window
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("IT Helpdesk Ticket Manager")
app.geometry("900x600")

#Create the main application title
title_label = ctk.CTkLabel(
    app,
    text="IT Helpdesk Ticket Manager",
    font=("Arial", 24, "bold")
)

title_label.pack(pady=20)

#Create the customer name input feild
name_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter customer name",
    width=300
)

name_entry.pack(pady=10)

#Create the issue description input field
issue_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter issue description",
    width=300
)

issue_entry.pack(pady=10)

#Create the ticket priority dropdown
priority_menu = ctk.CTkOptionMenu(
    app,
    values=["Low", "Medium", "High"],
    width=300
)

priority_menu.pack(pady=10)

#Create the Add Ticket button
add_button = ctk.CTkButton(
    app,
    text="Add Ticket",
    command=add_ticket
)

add_button.pack(pady=15)
# Create the ticket table
ticket_table = ctk.CTkTextbox(
    app,
    width=800,
    height=180
)

ticket_table.pack(pady=15)

# Create the Refresh button
refresh_button = ctk.CTkButton(
    app,
    text="Refresh Tickets",
    command=display_tickets
)

refresh_button.pack(pady=10)

# Create the ticket search input field
search_entry = ctk.CTkEntry(
    app,
    placeholder_text="Enter customer name to search",
    width=300
)

search_entry.pack(pady=10)

# Create the Search Ticket button
search_button = ctk.CTkButton(
    app,
    text="Search Ticket",
    command=search_tickets_gui
)
search_button.pack(pady=5)

#Load saved tickets before starting the GUI
load_tickets()

# Display saved tickets in the GUI
display_tickets()

#Start the GUI application
app.mainloop()