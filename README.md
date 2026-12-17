
# IT Helpdesk Ticket Management System

A Python-based IT Helpdesk Ticket Management System designed to manage customer support requests.

## Features

- Create new support tickets
- Set ticket priorities (Low, Medium, High)
- Track ticket status (Open, In Progress, Closed)
- View all tickets
- Search tickets by customer name
- Filter tickets by status
- Edit existing tickets
- Delete tickets
- Generate ticket reports
- Save and load tickets using CSV files
- Graphical User Interface built with CustomTkinter

## Technologies Used

- Python
- CustomTkinter
- CSV
- Git and GitHub

## Project Structure

- `helpdesk_manager.py` - Command-line application
- `helpdesk_gui.py` - Graphical application
- `tickets.csv` - Ticket data storage (created automatically)

## Installation

Install the required dependency:

```bash
pip install customtkinter
```

## Usage

Run the command-line version:

```bash
python helpdesk_manager.py
```

Run the graphical version:

```bash
python helpdesk_gui.py
```

## Data Storage

Ticket information is stored locally in a CSV file named `tickets.csv`.

## Purpose

This project was developed for educational purposes to practice Python programming, file handling, data management, and basic IT Helpdesk workflows.
