# IT Helpdesk Ticket Management System

#Import CSV module for data storage
import csv
# Store all support tickets
tickets = []

#Define the CSV file name
FILE_NAME = "tickets.csv"

#Load tickets from CSV file
def load_tickets():
    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
           reader = csv.DictReader(file)

           for row in reader:
            row["id"] = int(row["id"])
            tickets.append(row)

    except FileNotFoundError:
        pass 

# Save tickets to CSV file
def save_tickets():
    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["id", "name", "issue", "priority", "status"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(tickets)


# َAdd a new support ticket
def add_ticket():
    ticket_id = len(tickets) + 1

    name = input("Enter cuctomer name: ")
    #Validate customer name
    while not name.strip():
        print("Customer name cannot be empty!")
        name = input("Enter customer name: ")
    issue = input("Enter issue description: ")
    # Validate issue description
    while not issue.strip():
        print("issue description cannot be empty!")
        issue = input("Enter issue description: ")
    priority = input("Enter priority (Low/Medium/High): ")
    while priority.lower() not in ["low", "medium", "high"]:
        print("Invalid priority! Please enter Low, Medium, or High.")
        priority = input("Enter priority (Low/Medium/High): ")

    ticket = {
        "id": ticket_id,
        "name": name,
        "issue": issue,
        "priority": priority,
        "status": "open"
    }

    tickets.append(ticket)

    #Save tickets after adding a new ticket
    save_tickets()

    print("\nTicket added successfully!")

# Display all support tickets
def view_tickets():
    if not tickets:
        print("\nNo tickets found.")
        return

    for ticket in tickets:
        print("\n-------------------")
        print(f"Ticket ID: {ticket['id']}")
        print(f"Customer: {ticket['name']}")
        print(f"Issue: {ticket['issue']}")
        print(f"Priority: {ticket['priority']}")
        print(f"Status: {ticket['status']}")

# Search tickets by customer name
def search_tickets():
    search_name = input("Enter customer name to search:").lower()

    found = False

    for ticket in tickets:
        if search_name in ticket["name"].lower():
            print("\n--------------------")
            print(f"Ticket ID: {ticket['id']}")
            print(f"Customer: {ticket['name']}")
            print(f"Issue: {ticket['issue']}")
            print(f"Priority: {ticket['priority']}")
            print(f"Status: {ticket['status']}")

            found = True
    
    if not found:
        print("No matching tickets found.")

# Filter tickets by status
def filter_tickets():
    selected_status = input(
        "Enter status (Open/In Progress/Closed): "
    ).lower()

    found = False

    for ticket in tickets:
        if ticket["status"].lower() == selected_status:
            print(f"Ticket ID: {ticket['id']}")
            print(f"Customer: {ticket['name']}")
            print(f"Issue: {ticket['issue']}")
            print(f"Priority: {ticket['priority']}")
            print(f"Status: {ticket['status']}")

            found = True

    if not found:
        print("No tickets found with this status.")

#Run the interactive main menu


#Exit an existing support ticket
def edit_ticket():
    ticket_id = input("Enter Ticket ID to edit:")

    for ticket in tickets:
        if str(ticket["id"]) == ticket_id:
            print("Ticket found!")

            ticket["name"] = input("Enter new customer name: ")
            ticket["issue"] = input("Enter new issue description: ")
            ticket["priority"] = input("Enter new priority: ")

            #Save changes after editing a ticket
            save_tickets()

            print("Ticket updated successfully!")
            return

    print("Ticket not found.")

# Delete an existing support ticket
def delete_ticket():
    ticket_id = input("Enter Ticket ID to delete: ")

    for ticket in tickets:
        if str(ticket["id"])== ticket_id:
            tickets.remove(ticket)

# Save changes after deleting a ticket
            save_tickets()

            print("Ticket deleted successfully!")
            return

    print("Ticket not found.")

# Generate a summary report of ticket statistics
def ticket_report():
    total_tickets = len(tickets)

    open_tickets = sum(
        1 for ticket in tickets
        if ticket["status"].lower() == "open"
    )

    high_priority = sum(
        1 for ticket in tickets
        if ticket["priority"].lower() == "high"
    )

    print("\n==== Ticket Statistics ====")
    print(f"Total Tickets: {total_tickets}")
    print(f"Open Tickets: {total_tickets}")
    print(f"High Priority Tickets: {high_priority}")

def run_menu():
    while True:
        show_menu()

        print("4. Search Tickets")
        print("5. Filter Tickets")
        print("6. Edit Ticket")
        print("7. Delete Ticket")
        print("8. Ticket Statistics")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_ticket()

        elif choice == "2":
            view_tickets()

        elif choice == "3":
            print("Goodbye!")
            break

        elif choice =="4":
            search_tickets()

        elif choice =="5":
            filter_tickets()

        elif choice == "6":
            edit_ticket()

        elif choice == "7":
            delete_ticket() 

        elif choice == "8":
            ticket_report()   



        else:
            print("Invalid choice. Try again.")

# Display the main menu
def show_menu():
    print("\n==== IT Helpdesk Ticket Manager ====")
    print("1. Add New Ticket")
    print("2. View All Tickets")
    print("3. Exit")
# Start the application
load_tickets()    
run_menu()