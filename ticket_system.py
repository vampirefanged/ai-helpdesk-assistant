"""
Ticket System Module for AI Help Desk Assistant

This module manages support tickets, including creation, retrieval,
updating status, and persistence using JSON file storage.
"""

import json
import os
from datetime import datetime


# File path for persistent ticket storage
TICKETS_FILE = os.path.join(os.path.dirname(__file__), "data", "tickets.json")


def load_tickets():
    """
    Load tickets from the JSON file.

    Returns:
        list: List of ticket dictionaries. Empty list if file doesn't exist.
    """
    try:
        if os.path.exists(TICKETS_FILE):
            with open(TICKETS_FILE, "r") as file:
                return json.load(file)
    except (json.JSONDecodeError, IOError) as error:
        print(f"Error loading tickets: {error}")
    return []


def save_tickets(tickets):
    """
    Save tickets to the JSON file.

    Args:
        tickets (list): List of ticket dictionaries to save.

    Returns:
        bool: True if save was successful, False otherwise.
    """
    try:
        os.makedirs(os.path.dirname(TICKETS_FILE), exist_ok=True)
        with open(TICKETS_FILE, "w") as file:
            json.dump(tickets, file, indent=2, default=str)
        return True
    except IOError as error:
        print(f"Error saving tickets: {error}")
        return False


def create_ticket(name, email, category, subject, description, priority="medium"):
    """
    Create a new support ticket.

    Args:
        name (str): Name of the person submitting the ticket.
        email (str): Email address for follow-up.
        category (str): Issue category (e.g., 'network', 'software').
        subject (str): Brief description of the issue.
        description (str): Detailed description of the issue.
        priority (str): Priority level ('low', 'medium', 'high', 'critical').

    Returns:
        dict: The created ticket with all fields populated.
    """
    tickets = load_tickets()

    # Generate a ticket ID
    ticket_id = f"TKT-{len(tickets) + 1001:04d}"

    ticket = {
        "id": ticket_id,
        "name": name,
        "email": email,
        "category": category,
        "subject": subject,
        "description": description,
        "priority": priority,
        "status": "open",
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat(),
        "notes": []
    }

    tickets.append(ticket)
    save_tickets(tickets)

    return ticket


def get_ticket(ticket_id):
    """
    Retrieve a ticket by its ID.

    Args:
        ticket_id (str): The ticket ID to look up.

    Returns:
        dict or None: The ticket if found, None otherwise.
    """
    tickets = load_tickets()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket
    return None


def get_all_tickets():
    """
    Retrieve all tickets, sorted by creation date (newest first).

    Returns:
        list: All tickets sorted by creation date.
    """
    tickets = load_tickets()
    tickets.sort(key=lambda t: t["created_at"], reverse=True)
    return tickets


def update_ticket_status(ticket_id, new_status):
    """
    Update the status of a ticket.

    Args:
        ticket_id (str): The ticket ID to update.
        new_status (str): New status ('open', 'in_progress', 'resolved', 'closed').

    Returns:
        dict or None: The updated ticket, or None if not found.
    """
    valid_statuses = ["open", "in_progress", "resolved", "closed"]
    if new_status not in valid_statuses:
        return None

    tickets = load_tickets()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            ticket["status"] = new_status
            ticket["updated_at"] = datetime.now().isoformat()
            save_tickets(tickets)
            return ticket
    return None


def add_ticket_note(ticket_id, note_text):
    """
    Add a note to an existing ticket.

    Args:
        ticket_id (str): The ticket ID to add the note to.
        note_text (str): The note content.

    Returns:
        dict or None: The updated ticket, or None if not found.
    """
    tickets = load_tickets()
    for ticket in tickets:
        if ticket["id"] == ticket_id:
            note = {
                "text": note_text,
                "timestamp": datetime.now().isoformat()
            }
            ticket["notes"].append(note)
            ticket["updated_at"] = datetime.now().isoformat()
            save_tickets(tickets)
            return ticket
    return None


def get_ticket_stats():
    """
    Calculate ticket statistics for the dashboard.

    Returns:
        dict: Statistics including counts by status and priority.
    """
    tickets = load_tickets()

    stats = {
        "total": len(tickets),
        "by_status": {
            "open": 0,
            "in_progress": 0,
            "resolved": 0,
            "closed": 0
        },
        "by_priority": {
            "low": 0,
            "medium": 0,
            "high": 0,
            "critical": 0
        },
        "by_category": {}
    }

    for ticket in tickets:
        status = ticket.get("status", "open")
        priority = ticket.get("priority", "medium")
        category = ticket.get("category", "other")

        if status in stats["by_status"]:
            stats["by_status"][status] += 1
        if priority in stats["by_priority"]:
            stats["by_priority"][priority] += 1

        stats["by_category"][category] = stats["by_category"].get(category, 0) + 1

    return stats


def search_tickets(query):
    """
    Search tickets by keyword in subject and description.

    Args:
        query (str): Search query string.

    Returns:
        list: Matching tickets.
    """
    tickets = load_tickets()
    query_lower = query.lower()
    results = []

    for ticket in tickets:
        if (query_lower in ticket.get("subject", "").lower() or
                query_lower in ticket.get("description", "").lower() or
                query_lower in ticket.get("id", "").lower()):
            results.append(ticket)

    return results
