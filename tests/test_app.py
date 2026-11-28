"""
Automated tests for the AI Help Desk Assistant.

Run with:  python -m pytest -v

Each test uses a temporary tickets file so the real data/tickets.json
is never modified.
"""

import os
import sys

import pytest

# Make the project root importable when running from the tests folder
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import ticket_system  # noqa: E402
from app import app  # noqa: E402
from knowledge_base import (  # noqa: E402
    calculate_relevance_score,
    generate_ai_response,
    get_all_categories,
    get_category_entries,
    search_knowledge_base,
)


@pytest.fixture(autouse=True)
def temp_tickets_file(tmp_path, monkeypatch):
    """Redirect ticket storage to a temporary file for every test."""
    monkeypatch.setattr(ticket_system, "TICKETS_FILE", str(tmp_path / "tickets.json"))


@pytest.fixture
def client():
    """Flask test client."""
    app.config["TESTING"] = True
    with app.test_client() as test_client:
        yield test_client


# ------------------------------------------------------------
# Knowledge base / AI matching
# ------------------------------------------------------------

def test_exact_phrase_scores_highest():
    assert calculate_relevance_score("i need to reset password", ["reset password"]) == 1.0


def test_unrelated_query_scores_low():
    assert calculate_relevance_score("what is for lunch", ["printer offline"]) < 0.3


def test_search_finds_password_article():
    results = search_knowledge_base("forgot password")
    assert results
    assert results[0]["category_key"] == "password"


def test_search_results_sorted_by_score():
    results = search_knowledge_base("wifi connection slow")
    scores = [r["score"] for r in results]
    assert scores == sorted(scores, reverse=True)


def test_ai_response_high_confidence():
    response = generate_ai_response("My printer is offline")
    assert response["status"] == "found"
    assert response["category"] == "Hardware & Devices"


def test_ai_response_security_is_critical():
    response = generate_ai_response("I think I have a virus")
    assert response["severity"] == "critical"


def test_ai_response_not_found_fallback():
    response = generate_ai_response("xyzzy plugh")
    assert response["status"] == "not_found"
    assert "ext. 4357" in response["answer"]


def test_categories_listed():
    keys = {c["key"] for c in get_all_categories()}
    assert keys == {"password", "network", "email", "software", "hardware", "security"}


def test_unknown_category_returns_none():
    assert get_category_entries("does-not-exist") is None


# ------------------------------------------------------------
# Ticket system
# ------------------------------------------------------------

def test_create_and_get_ticket():
    ticket = ticket_system.create_ticket("Ana", "ana@x.com", "network", "No WiFi", "Details")
    assert ticket["id"] == "TKT-1001"
    assert ticket["status"] == "open"
    assert ticket_system.get_ticket("TKT-1001")["subject"] == "No WiFi"


def test_ticket_ids_increment():
    ticket_system.create_ticket("A", "a@x.com", "email", "S1", "D1")
    second = ticket_system.create_ticket("B", "b@x.com", "email", "S2", "D2")
    assert second["id"] == "TKT-1002"


def test_update_status_valid_and_invalid():
    ticket_system.create_ticket("A", "a@x.com", "email", "S", "D")
    assert ticket_system.update_ticket_status("TKT-1001", "resolved")["status"] == "resolved"
    assert ticket_system.update_ticket_status("TKT-1001", "bogus") is None
    assert ticket_system.update_ticket_status("TKT-9999", "open") is None


def test_add_note():
    ticket_system.create_ticket("A", "a@x.com", "email", "S", "D")
    ticket = ticket_system.add_ticket_note("TKT-1001", "Called user")
    assert ticket["notes"][0]["text"] == "Called user"


def test_stats_on_empty_store():
    stats = ticket_system.get_ticket_stats()
    assert stats["total"] == 0
    assert stats["by_status"]["open"] == 0


def test_search_tickets():
    ticket_system.create_ticket("A", "a@x.com", "hardware", "Printer jam", "Tray 2")
    assert len(ticket_system.search_tickets("printer")) == 1
    assert ticket_system.search_tickets("monitor") == []


# ------------------------------------------------------------
# Flask pages and API
# ------------------------------------------------------------

@pytest.mark.parametrize("path", ["/", "/chat", "/knowledge-base", "/knowledge-base/network", "/tickets"])
def test_pages_load(client, path):
    assert client.get(path).status_code == 200


def test_404_page(client):
    assert client.get("/no-such-page").status_code == 404
    assert client.get("/knowledge-base/no-such-category").status_code == 404


def test_chat_api_returns_answer(client):
    resp = client.post("/api/chat", json={"message": "how do I connect to the vpn"})
    assert resp.status_code == 200
    assert resp.get_json()["category"] == "Network & Connectivity"


@pytest.mark.parametrize("body", [{}, {"message": ""}, {"message": "   "}, {"message": 123}])
def test_chat_api_rejects_bad_input(client, body):
    assert client.post("/api/chat", json=body).status_code == 400


def test_chat_api_rejects_long_message(client):
    assert client.post("/api/chat", json={"message": "a" * 501}).status_code == 400


def test_chat_api_rejects_non_json(client):
    resp = client.post("/api/chat", data="not json", content_type="text/plain")
    assert resp.status_code == 400


def test_search_api(client):
    assert client.get("/api/search?q=printer").get_json()["count"] >= 1
    assert client.get("/api/search").status_code == 400


VALID_TICKET = {
    "name": "Test User",
    "email": "test@example.com",
    "category": "software",
    "subject": "App crashing",
    "description": "Crashes on startup",
    "priority": "high",
}


def test_create_ticket_api(client):
    resp = client.post("/api/tickets", json=VALID_TICKET)
    assert resp.status_code == 201
    assert resp.get_json()["ticket"]["priority"] == "high"


@pytest.mark.parametrize("field,value", [
    ("email", "not-an-email"),
    ("name", ""),
    ("priority", "urgent!!"),
])
def test_create_ticket_api_validation(client, field, value):
    body = dict(VALID_TICKET, **{field: value})
    assert client.post("/api/tickets", json=body).status_code == 400


def test_ticket_status_and_notes_api(client):
    client.post("/api/tickets", json=VALID_TICKET)
    resp = client.put("/api/tickets/TKT-1001/status", json={"status": "in_progress"})
    assert resp.get_json()["ticket"]["status"] == "in_progress"

    resp = client.post("/api/tickets/TKT-1001/notes", json={"note": "Reinstalled app"})
    assert resp.status_code == 200

    assert client.post("/api/tickets/TKT-1001/notes", json={}).status_code == 400
    assert client.get("/api/tickets/TKT-9999").status_code == 404


def test_stats_api(client):
    client.post("/api/tickets", json=VALID_TICKET)
    assert client.get("/api/stats").get_json()["total"] == 1
