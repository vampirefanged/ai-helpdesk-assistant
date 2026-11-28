"""
AI Help Desk Assistant - Main Application

A Flask web application that provides automated IT support through
an AI-powered knowledge base, interactive chat interface, and
ticket management system.

Author: Chiara Melagrani - Student Developer
Technology: Python Flask, HTML/CSS/JavaScript
AI Tools Used: Claude (Anthropic)
"""

from flask import Flask, render_template, request, jsonify
from knowledge_base import (
    search_knowledge_base,
    generate_ai_response,
    get_all_categories,
    get_category_entries
)
from ticket_system import (
    create_ticket,
    get_ticket,
    get_all_tickets,
    update_ticket_status,
    add_ticket_note,
    get_ticket_stats
)
import re
from datetime import datetime

# Initialize Flask application
app = Flask(__name__)

# Allowed ticket priority levels
VALID_PRIORITIES = ["low", "medium", "high", "critical"]


# ============================================================
# Template Filters
# ============================================================

@app.template_filter('datetime')
def format_datetime(value):
    """Format ISO datetime string to a readable format."""
    try:
        dt = datetime.fromisoformat(value)
        return dt.strftime("%b %d, %Y at %I:%M %p")
    except (ValueError, TypeError):
        return value


# ============================================================
# Page Routes
# ============================================================

@app.route("/")
def home():
    """Render the home page with category overview."""
    categories = get_all_categories()
    stats = get_ticket_stats()
    return render_template("index.html", categories=categories, stats=stats)


@app.route("/chat")
def chat():
    """Render the AI chat interface."""
    categories = get_all_categories()
    return render_template("chat.html", categories=categories)


@app.route("/tickets")
def tickets_page():
    """Render the ticket management page."""
    tickets = get_all_tickets()
    stats = get_ticket_stats()
    return render_template("tickets.html", tickets=tickets, stats=stats)


@app.route("/knowledge-base")
def knowledge_base_page():
    """Render the knowledge base browsing page."""
    categories = get_all_categories()
    return render_template("knowledge_base.html", categories=categories)


@app.route("/knowledge-base/<category_key>")
def category_page(category_key):
    """Render a specific knowledge base category page."""
    category = get_category_entries(category_key)
    if category is None:
        return render_template("404.html"), 404
    return render_template(
        "category.html",
        category=category,
        category_key=category_key
    )


# ============================================================
# API Routes
# ============================================================

@app.route("/api/chat", methods=["POST"])
def api_chat():
    """
    Process a chat message and return an AI-generated response.

    Expects JSON: {"message": "user's question"}
    Returns JSON with the AI response, confidence level, and related topics.
    """
    data = request.get_json(silent=True) or {}
    if not isinstance(data.get("message"), str):
        return jsonify({"error": "Message is required"}), 400

    user_message = data["message"].strip()

    # Validate input
    if len(user_message) == 0:
        return jsonify({"error": "Message cannot be empty"}), 400

    if len(user_message) > 500:
        return jsonify({"error": "Message is too long (max 500 characters)"}), 400

    # Generate AI response from knowledge base
    response = generate_ai_response(user_message)

    return jsonify({
        "response": response["answer"],
        "question": response["question"],
        "category": response["category"],
        "icon": response["icon"],
        "confidence": response["confidence"],
        "severity": response["severity"],
        "status": response["status"],
        "related": response.get("related", [])
    })


@app.route("/api/search", methods=["GET"])
def api_search():
    """
    Search the knowledge base.

    Query parameter: q (search query string)
    Returns JSON list of matching knowledge base entries.
    """
    query = request.args.get("q", "").strip()

    if not query:
        return jsonify({"error": "Search query is required"}), 400

    results = search_knowledge_base(query)

    return jsonify({
        "query": query,
        "results": results,
        "count": len(results)
    })


@app.route("/api/tickets", methods=["GET"])
def api_get_tickets():
    """
    Retrieve all tickets.

    Returns JSON list of all support tickets.
    """
    tickets = get_all_tickets()
    return jsonify({"tickets": tickets, "count": len(tickets)})


@app.route("/api/tickets", methods=["POST"])
def api_create_ticket():
    """
    Create a new support ticket.

    Expects JSON with: name, email, category, subject, description, priority
    Returns the created ticket.
    """
    data = request.get_json(silent=True) or {}

    # Validate required fields
    required_fields = ["name", "email", "category", "subject", "description"]
    for field in required_fields:
        value = data.get(field, "")
        if not isinstance(value, str) or not value.strip():
            return jsonify({"error": f"{field} is required"}), 400

    # Validate priority against the allowed values
    priority = str(data.get("priority", "medium")).strip().lower()
    if priority not in VALID_PRIORITIES:
        return jsonify({"error": "Invalid priority"}), 400

    # Validate email format
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if not re.match(email_pattern, data["email"]):
        return jsonify({"error": "Invalid email format"}), 400

    # Create the ticket
    ticket = create_ticket(
        name=data["name"].strip(),
        email=data["email"].strip(),
        category=data["category"].strip(),
        subject=data["subject"].strip(),
        description=data["description"].strip(),
        priority=priority
    )

    return jsonify({
        "message": "Ticket created successfully",
        "ticket": ticket
    }), 201


@app.route("/api/tickets/<ticket_id>", methods=["GET"])
def api_get_ticket(ticket_id):
    """
    Retrieve a specific ticket by ID.

    Returns the ticket details or 404 if not found.
    """
    ticket = get_ticket(ticket_id)
    if ticket is None:
        return jsonify({"error": "Ticket not found"}), 404
    return jsonify({"ticket": ticket})


@app.route("/api/tickets/<ticket_id>/status", methods=["PUT"])
def api_update_ticket_status(ticket_id):
    """
    Update a ticket's status.

    Expects JSON: {"status": "new_status"}
    Valid statuses: open, in_progress, resolved, closed
    """
    data = request.get_json(silent=True) or {}
    new_status = data.get("status", "")

    ticket = update_ticket_status(ticket_id, new_status)
    if ticket is None:
        return jsonify({"error": "Invalid ticket ID or status"}), 400

    return jsonify({
        "message": "Ticket status updated",
        "ticket": ticket
    })


@app.route("/api/tickets/<ticket_id>/notes", methods=["POST"])
def api_add_ticket_note(ticket_id):
    """
    Add a note to a ticket.

    Expects JSON: {"note": "note text"}
    """
    data = request.get_json(silent=True) or {}
    note_text = str(data.get("note", "")).strip()

    if not note_text:
        return jsonify({"error": "Note text is required"}), 400

    ticket = add_ticket_note(ticket_id, note_text)
    if ticket is None:
        return jsonify({"error": "Ticket not found"}), 404

    return jsonify({
        "message": "Note added successfully",
        "ticket": ticket
    })


@app.route("/api/stats", methods=["GET"])
def api_stats():
    """
    Get ticket statistics for the dashboard.

    Returns counts by status, priority, and category.
    """
    stats = get_ticket_stats()
    return jsonify(stats)


@app.route("/api/categories", methods=["GET"])
def api_categories():
    """
    Get all knowledge base categories.

    Returns list of categories with their icons and entry counts.
    """
    categories = get_all_categories()
    return jsonify({"categories": categories})


# ============================================================
# Error Handlers
# ============================================================

@app.errorhandler(404)
def page_not_found(error):
    """Handle 404 Not Found errors."""
    return render_template("404.html"), 404


@app.errorhandler(500)
def internal_server_error(error):
    """Handle 500 Internal Server errors."""
    return jsonify({"error": "Internal server error"}), 500


# ============================================================
# Application Entry Point
# ============================================================

if __name__ == "__main__":
    app.run(debug=False, host="127.0.0.1", port=5000)
