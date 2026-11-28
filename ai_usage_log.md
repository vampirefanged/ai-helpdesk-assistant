# AI Usage Log — AI Help Desk Assistant

**AI Tool Used**: Claude (Anthropic)  
**Project**: AI Help Desk Assistant  
**Developer**: Chiara Melagrani - Student Developer  
**Date Range**: November 2026

---

## Interaction 1: Project Architecture Planning

**Prompt**: "I'm building an AI Help Desk Assistant web application. Help me plan the architecture — what technology stack should I use, what modules do I need, and how should I structure the project?"

**AI Response**: Claude recommended a Python Flask architecture with three core modules: a knowledge base engine for AI-powered responses, a ticket management system for persistent support tracking, and a Flask web server with RESTful API endpoints. The suggested tech stack was Python/Flask for the backend, vanilla HTML/CSS/JavaScript for the frontend, and JSON file storage for data persistence.

**Student Modifications**: I chose to keep the stack simple without a database since JSON persistence is sufficient for a demo application. I also decided to use CSS custom properties for theming instead of a framework like Bootstrap.

**Final Implementation**: Three-module architecture (app.py, knowledge_base.py, ticket_system.py) with a Flask server, Jinja2 templates, and JSON file storage.

---

## Interaction 2: Knowledge Base Design

**Prompt**: "Design a comprehensive IT support knowledge base with categories for common help desk issues. Include detailed troubleshooting steps for each topic."

**AI Response**: Claude generated a structured knowledge base with 6 categories: Password & Account Issues, Network & Connectivity, Email & Communication, Software & Applications, Hardware & Devices, and Security & Data Protection. Each category contained 2-3 entries with keyword arrays, questions, detailed multi-step answers, and severity levels.

**Student Modifications**: I expanded some answers to include more specific troubleshooting steps. I also added severity levels (low, medium, high, critical) to help prioritize issues. I organized entries with icons for each category.

**Final Implementation**: A Python dictionary-based knowledge base with 16 articles across 6 categories, each with keyword matching, severity classification, and step-by-step solutions.

---

## Interaction 3: AI Search Algorithm

**Prompt**: "Create a search algorithm that can match user queries to knowledge base entries using keyword matching and fuzzy string matching. It should handle typos and return a relevance score."

**AI Response**: Claude designed a `calculate_relevance_score()` function using three matching strategies: exact phrase matching (score 1.0), word overlap scoring (score up to 0.8), and fuzzy matching using Python's `difflib.SequenceMatcher` (score up to 0.7). The algorithm returns a normalized score between 0 and 1.

**Student Modifications**: I adjusted the threshold values to reduce false positives — changed the minimum threshold from 0.2 to 0.3 for search results, and set the high-confidence threshold at 0.5 for the AI response generator. I also added a `generate_ai_response()` wrapper that classifies responses as "found," "partial," or "not_found."

**Final Implementation**: A multi-strategy relevance scoring system with configurable thresholds, used by both the search API and the chat API to deliver appropriately confident responses.

---

## Interaction 4: Flask Application Routes

**Prompt**: "Set up Flask routes for the help desk application including page routes for home, chat, knowledge base, and tickets, plus API endpoints for chat messages, search, and ticket CRUD operations."

**AI Response**: Claude generated a Flask application with 5 page routes (home, chat, knowledge base, category detail, tickets) and 7 API endpoints (/api/chat, /api/search, /api/tickets GET/POST, /api/tickets/<id>, /api/tickets/<id>/status, /api/tickets/<id>/notes).

**Student Modifications**: I added input validation for all API endpoints, including email format validation using regex, message length limits (500 characters), and required field checking. I also added a custom Jinja2 datetime filter and proper error handlers for 404 and 500 responses.

**Final Implementation**: A complete Flask application with page rendering, RESTful API endpoints, input validation, and error handling.

---

## Interaction 5: Ticket System Module

**Prompt**: "Build a ticket management system with functions for creating, retrieving, updating, and searching tickets. Tickets should be saved to a JSON file for persistence."

**AI Response**: Claude created a ticket_system.py module with functions for CRUD operations, ticket searching, and statistics calculation. Each ticket includes an auto-generated ID, timestamps, status tracking, and a notes array.

**Student Modifications**: I added the `get_ticket_stats()` function to calculate dashboard statistics by status, priority, and category. I also improved error handling in the `load_tickets()` and `save_tickets()` functions to handle file I/O errors gracefully.

**Final Implementation**: A complete ticket management module with 8 functions, JSON persistence, auto-incrementing IDs (TKT-1001 format), and comprehensive statistics reporting.

---

## Interaction 6: Chat Interface Design

**Prompt**: "Create a chat interface with a sidebar for quick topics, a message area with user/bot message styling, typing indicators, and a character counter input."

**AI Response**: Claude generated an HTML template with a split layout — a sidebar with category buttons and common questions, and a main chat area with message bubbles, typing animation, and an input bar with character counting.

**Student Modifications**: I refined the CSS animations for the typing indicator, adjusted the message bubble styling for better readability, and added the "related topics" section that displays clickable buttons for follow-up questions. I also added the "submit a ticket" suggestion at the bottom of each response.

**Final Implementation**: A polished chat interface with sidebar navigation, animated messages, confidence badges, severity indicators, related topic suggestions, and responsive mobile layout.

---

## Interaction 7: CSS Design System

**Prompt**: "Create a modern, clean CSS design system using custom properties for the help desk application. It should include styles for navigation, cards, buttons, badges, forms, modals, and responsive breakpoints."

**AI Response**: Claude generated a comprehensive stylesheet with CSS custom properties for theming, component styles for all UI elements, and responsive breakpoints at 768px. The design used a blue primary color scheme with an Inter font family.

**Student Modifications**: I fine-tuned the color palette for better accessibility contrast ratios. I added specific badge styles for ticket priorities and statuses (color-coded). I also improved the mobile layout for the chat page, making the sidebar collapsible.

**Final Implementation**: A 600+ line stylesheet with a complete design system, responsive layout, and consistent component styling across all pages.

---

## Interaction 8: Knowledge Base Browse Page

**Prompt**: "Create a knowledge base browsing page with real-time search, category cards with icons, and an article detail page with expandable/collapsible answers."

**AI Response**: Claude generated two templates: a knowledge base index page with a search bar and category grid, and a category detail page with accordion-style article cards. The search uses debounced API calls for real-time results.

**Student Modifications**: I added the search debounce (300ms delay) to prevent excessive API calls while typing. I also added a "Was this helpful?" feedback feature at the bottom of each article, and made the first article expand by default on the category page.

**Final Implementation**: A two-level knowledge base browser with real-time search, animated category cards, expandable articles, and user feedback buttons.

---

## Interaction 9: Ticket Management Page

**Prompt**: "Build a ticket management page with a statistics bar, a sortable tickets table, a create ticket modal form with validation, and a view ticket detail modal."

**AI Response**: Claude generated a tickets page with stats cards, a data table, a creation form modal, and a detail view modal. The form includes fields for name, email, category, priority, subject, and description.

**Student Modifications**: I added client-side form validation feedback, the status update dropdown directly in the table rows for quick updates, and improved the modal styling. I also added the ticket notes display in the detail view.

**Final Implementation**: A full ticket management interface with dashboard stats, data table, creation modal with validation, detail view modal, and inline status updates.

---

## Interaction 10: Error Handling and Input Validation

**Prompt**: "Review the application and add comprehensive error handling, input validation, and edge case handling. Include both client-side and server-side validation."

**AI Response**: Claude recommended adding email regex validation, message length limits, required field checking, JSON parse error handling, and graceful fallbacks for missing data. It also suggested adding try-catch blocks in JavaScript for API calls.

**Student Modifications**: I added the email validation regex pattern, implemented the 500-character limit for chat messages, added empty-state messages for the tickets page, and improved the error messages to be user-friendly rather than technical.

**Final Implementation**: Comprehensive validation on both client and server sides, with descriptive error messages, graceful degradation, and proper HTTP status codes for all API responses.

---

## Interaction 11: Documentation

**Prompt**: "Create the project documentation including a requirements.md with functional and non-functional requirements, and a README.md with installation instructions, usage guide, and project structure."

**AI Response**: Claude generated comprehensive documentation following the project specification: a requirements document with problem statement, objectives, functional requirements (FR-1 through FR-4), non-functional requirements, assumptions, and scope; and a README with badges, features, installation steps, usage guide, project structure tree, and future enhancements.

**Student Modifications**: I customized the installation instructions for the specific dependencies used. I updated the future enhancements section to reflect realistic next steps. I also added the project structure diagram to help others understand the codebase organization. I also included screenshots from the AI Chat Assistant Help Desk. 

**Final Implementation**: Two complete documentation files ready for submission, covering all required sections specified in the project rubric.

---

## Interaction 12: Testing and Debugging

**Prompt**: "Help me test the application. Create test cases for the knowledge base search algorithm, ticket system, and API endpoints."

**AI Response**: Claude suggested test scenarios including: exact keyword matching, fuzzy matching with typos, no-match queries, ticket creation with valid/invalid data, status updates, and API error responses.

**Student Modifications**: I ran through each test case manually and fixed a few issues: adjusted the fuzzy matching threshold to avoid false positives on very short queries, fixed the ticket statistics calculation for empty ticket lists, and ensured proper JSON encoding of datetime objects. I also ran the app and tests on Ubuntu and included a screenshot of the 35 tests passing.

**Final Implementation**: All test cases passing, with the application handling edge cases gracefully including empty inputs, very long messages, invalid emails, and malformed API requests.

---

## Interaction 13: Security Review, Automated Tests and GitHub Preparation

**Prompt**: "Help me set up the GitHub repository for the project."

**AI Response**: Before preparing the repository, Claude reviewed the code and found issues: user-typed text (chat messages, ticket fields, notes) was inserted into the page as raw HTML, allowing script injection (XSS); the ticket API crashed on a non-JSON request body; any priority value was accepted; and testing had only been done by hand. Claude added an `escapeHtml()` helper, hardened the API validation, wrote a 35-test pytest suite, and produced a script that builds an incremental commit history.

**Student Modifications**: Alterations in some files. Overall, I was happy with the error Claude caught and fixed while aiding in set up with the GitHub repo.

**Final Implementation**: All user text is now escaped before display, invalid API input returns HTTP 400 instead of crashing, and `python -m pytest` runs 35 passing tests covering the AI matching engine, the ticket system and every API endpoint.

---

## Summary

| Metric | Value |
|--------|-------|
| Total AI Interactions | 13 |
| AI Tool Used | Claude (Anthropic) |
| Primary Use Cases | Architecture, code generation, design, documentation, security review, testing |
| Student Contribution | Customization, validation, testing, refinement |
| Development Approach | AI-assisted with human review and modification |
