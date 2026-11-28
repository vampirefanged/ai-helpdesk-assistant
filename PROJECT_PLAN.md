# Project Planning Document — AI Help Desk Assistant

**Developer**: Chiara Melagrani
**Course Project**: AI-Assisted Software Development
**AI Tool Used**: Claude (Anthropic)

---

## 1. Problem Statement

IT support teams spend a large share of their time answering the same questions: password resets, WiFi problems, printer issues, software installs. Employees wait in a queue for answers that already exist, and IT staff lose time they could spend on problems that need a person.

The AI Help Desk Assistant gives employees a self-service place to get instant, step-by-step answers to common IT questions, and a ticket system for the issues that still need human help.

## 2. Project Objectives

1. Answer common IT support questions instantly through a chat interface.
2. Match free-text questions to the right article, even with typos or different wording.
3. Show how confident the answer is and suggest related topics.
4. Let users browse and search a categorized knowledge base.
5. Let users submit support tickets and let staff track them through to resolution.
6. Deliver a responsive web interface that works on desktop and mobile.
7. Demonstrate AI-assisted development across planning, coding, testing and documentation.

## 3. Functional Requirements

Full detail is in [requirements.md](requirements.md). Summary:

| ID | Requirement |
|----|-------------|
| FR-1 | AI chat assistant: accepts a natural-language question, returns the best-matching answer with a confidence level, related topics, and a fallback when nothing matches. Rejects empty or over-long input. |
| FR-2 | Knowledge base: 17 articles in 6 categories, browsable by category and searchable by keyword. |
| FR-3 | Ticket system: create tickets (name, email, category, priority, subject, description), unique IDs (TKT-1001…), view details, update status, add notes, dashboard statistics. |
| FR-4 | User interface: navigation bar, home page with search and dashboard, chat page with quick-topic sidebar, responsive layout. |

## 4. System Features

| Feature | What it does |
|---------|--------------|
| AI chat assistant | Matches a typed question to the knowledge base and replies with step-by-step instructions, a confidence badge (high / medium / low), the category, a priority warning for serious issues, and clickable related topics. |
| Relevance scoring engine | Combines exact phrase matching, word-overlap scoring and fuzzy string matching (`difflib`) so slightly different wording or typos still find the right answer. |
| Knowledge base | 17 articles across Password & Account, Network, Email, Software, Hardware, and Security, each with a severity level. Expandable articles with "Was this helpful?" feedback. |
| Live search | Search-as-you-type on the knowledge base page (debounced at 300 ms) and a quick search on the home page. |
| Ticket management | Create tickets through a validated form, view details and notes, change status inline (open → in progress → resolved → closed). Saved to a JSON file. |
| Dashboard | Ticket counts by status on the home and tickets pages. |
| Input validation & security | Server-side checks on every API endpoint (required fields, email format, allowed priorities, length limits, invalid JSON) and HTML escaping of user text to prevent script injection. |
| Automated tests | 35 pytest tests covering the matching engine, the ticket system and every API endpoint. |

## 5. Software Design

### 5.1 Architecture

The application uses a layered design: the browser talks to a Flask web layer, which calls two independent logic modules. Neither logic module knows about Flask, so each can be tested on its own.

```mermaid
flowchart LR
    U[User's browser<br/>HTML · CSS · JavaScript] -- page requests --> F
    U -- JSON API calls --> F
    F[app.py<br/>Flask routes, validation,<br/>error handlers] --> K[knowledge_base.py<br/>articles + relevance scoring]
    F --> T[ticket_system.py<br/>ticket CRUD + statistics]
    T --> D[(data/tickets.json)]
    F --> J[templates/<br/>Jinja2 pages]
```

### 5.2 Modules

| Module | Responsibility | Key functions |
|--------|----------------|---------------|
| `app.py` | Page routes, REST API, input validation, error handling | `api_chat`, `api_search`, `api_create_ticket`, `api_update_ticket_status` |
| `knowledge_base.py` | Stores articles and finds the best match for a question | `calculate_relevance_score`, `search_knowledge_base`, `generate_ai_response` |
| `ticket_system.py` | Creates, reads, updates and summarizes tickets; JSON persistence | `create_ticket`, `get_ticket`, `update_ticket_status`, `add_ticket_note`, `get_ticket_stats` |
| `templates/` | Page layouts built on a shared `base.html` | `index`, `chat`, `knowledge_base`, `category`, `tickets`, `404` |
| `static/` | Styling and shared browser code | `style.css`, `main.js` (`escapeHtml`, menus, modals) |
| `tests/test_app.py` | Automated test suite | 35 pytest tests |

### 5.3 How a chat question is answered

1. The browser sends `POST /api/chat` with the user's message.
2. `app.py` checks the message is present, is text, and is 500 characters or fewer.
3. `generate_ai_response()` scores the message against every article's keywords.
4. The score decides the reply: **≥ 0.5** returns the article with high/medium confidence; **0.3–0.5** returns it as a possible match with low confidence; **below 0.3** returns a fallback listing the categories and how to reach IT.
5. The browser shows the answer with badges and related topics, escaping any user text.

### 5.4 Data model

**Knowledge base article** (in code): `keywords`, `question`, `answer`, `severity` (low / medium / high / critical), grouped under a category with a `title` and `icon`.

**Ticket** (in `data/tickets.json`): `id`, `name`, `email`, `category`, `subject`, `description`, `priority`, `status`, `created_at`, `updated_at`, `notes[]`.

### 5.5 API endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| POST | `/api/chat` | Get an AI answer for a question |
| GET | `/api/search?q=` | Search the knowledge base |
| GET | `/api/categories` | List categories |
| GET / POST | `/api/tickets` | List tickets / create a ticket |
| GET | `/api/tickets/<id>` | Get one ticket |
| PUT | `/api/tickets/<id>/status` | Change a ticket's status |
| POST | `/api/tickets/<id>/notes` | Add a note to a ticket |
| GET | `/api/stats` | Ticket statistics |

## 6. Technology Stack

| Layer | Technology | Why |
|-------|------------|-----|
| Language | Python 3.8+ | Readable, widely taught, strong standard library |
| Web framework | Flask 3 | Lightweight, simple routing and templating, easy to test |
| Templates | Jinja2 | Comes with Flask; shared base layout for every page |
| Frontend | HTML5, CSS3, vanilla JavaScript | No build step; CSS custom properties for a consistent theme |
| Matching | Python `difflib` + keyword scoring | No external AI service or API key needed; fast and predictable |
| Storage | JSON file | Enough for a demo; no database to install |
| Testing | pytest | Standard Python test runner; Flask's test client for the API |
| Version control | Git + GitHub | Required by the project; SSH-signed commits |
| AI assistant | Claude (Anthropic) | Used for design, code generation, review, testing and documentation |

## 7. Development Timeline

| Date | Phase | Work completed |
|------|-------|----------------|
| Nov 22, 2026 | Planning & requirements | Chose the AI Help Desk Assistant project; defined requirements, features and architecture. |
| Nov 22, 2026 | Implementation | Built the knowledge base and matching engine, ticket system, Flask routes and API, and all page templates and styling. |
| Nov 22, 2026 | Initial testing & docs | Tested the matching engine, ticket system and routes; wrote requirements.md, README.md and the AI usage log. |
| Nov 27, 2026 | Review & hardening | Code review found and fixed a script-injection (XSS) issue and gaps in API validation; added the 35-test pytest suite. |
| Nov 27, 2026 | Source control | Created the GitHub repository and pushed the commit history; set up SSH commit signing. |
| Nov 27, 2026 | Verification & demo materials | Ran the app and tests locally; captured screenshots of every page and the passing test run; added them to the README. |
| Nov 27, 2026 | Final review | Checked every deliverable against the assignment; added this planning document. |

## 8. Risks and Mitigations

| Risk | Mitigation |
|------|------------|
| Keyword matching misses unusual wording | Fuzzy matching, multiple keywords per article, a low-confidence tier, and a fallback that points to tickets |
| Malicious input in chat or tickets | Server-side validation on every endpoint and HTML escaping in the browser |
| Lost ticket data | JSON file persistence with error handling on load and save |
| Changes breaking existing features | 35 automated tests run with one command |
