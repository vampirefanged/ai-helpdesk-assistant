# AI Help Desk Assistant

An AI-powered IT support application that provides automated responses to common technical questions, features a browsable knowledge base, and includes a ticket management system.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## Project Overview

The AI Help Desk Assistant is a web application designed to reduce IT support ticket volume by providing instant, intelligent answers to common technical questions. It uses keyword matching and relevance scoring to analyze user queries and return the most relevant solutions from a comprehensive knowledge base.

This project was developed as part of an AI-Assisted Software Development course, demonstrating the use of AI tools throughout the software development lifecycle.

## Features

- **AI Chat Assistant**: Natural language chat interface that understands IT support queries and returns relevant answers with confidence scoring
- **Knowledge Base**: Categorized articles covering passwords, networking, email, software, hardware, and security topics
- **Ticket System**: Full-featured support ticket creation and management with status tracking
- **Smart Search**: Real-time search with fuzzy matching and relevance scoring
- **Dashboard**: Visual overview of ticket statistics (open, in progress, resolved)
- **Responsive Design**: Clean, modern UI that works on desktop and mobile devices
- **Related Topics**: Suggests related articles to help users find additional solutions

## Screenshots

### Home Page
![Home page](screenshots/home.png)

### AI Chat Interface
![Chat interface](screenshots/chat.png)

### Knowledge Base
![Knowledge base](screenshots/knowledge-base.png)

### Ticket Management
![Tickets page](screenshots/tickets.png)

## Installation Instructions

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/ai-helpdesk-assistant.git
   cd ai-helpdesk-assistant
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Open in browser**
   Navigate to `http://localhost:5000`

## Running the Tests

The project includes 35 automated tests covering the AI matching engine, the ticket system and every API endpoint (including input validation):

```bash
python -m pytest -v
```

Tests write to a temporary file, so your real ticket data is never touched.

![All 35 tests passing](screenshots/tests.png)

## Usage Guide

### Getting Quick Answers
1. Go to the **Chat Assistant** page
2. Type your IT question in natural language (e.g., "I can't connect to WiFi")
3. The AI will analyze your question and return the best matching solution
4. Click on related topics for additional help

### Browsing the Knowledge Base
1. Go to the **Knowledge Base** page
2. Click on a category to browse articles
3. Use the search bar to find specific topics
4. Click on an article to expand its detailed answer

### Submitting a Support Ticket
1. Go to the **Tickets** page
2. Click **+ New Ticket**
3. Fill in your name, email, category, priority, subject, and description
4. Click **Submit Ticket**
5. Your ticket will receive a unique ID (e.g., TKT-1001) for tracking

### Managing Tickets
1. View all tickets on the **Tickets** page
2. Click **View** to see ticket details and notes
3. Use the status dropdown to update ticket status
4. Track ticket statistics in the dashboard

## Technologies Used

- **Backend**: Python 3, Flask (web framework)
- **Frontend**: HTML5, CSS3, JavaScript (vanilla)
- **Data Storage**: JSON file-based persistence
- **AI/NLP**: Custom keyword matching with fuzzy string matching (difflib)
- **Design**: CSS custom properties, responsive grid layout, Inter font
- **Testing**: pytest
- **Version Control**: Git & GitHub

## Project Structure

```
ai-helpdesk-assistant/
├── app.py                  # Main Flask application (routes & API)
├── knowledge_base.py       # AI knowledge base & search engine
├── ticket_system.py        # Ticket management system
├── requirements.md         # Project requirements document
├── README.md               # This file
├── ai_usage_log.md         # AI development usage log
├── requirements.txt        # Python dependencies
├── data/
│   └── tickets.json        # Persistent ticket storage (created at runtime)
├── screenshots/            # Screenshots used in this README
├── tests/
│   └── test_app.py         # Automated test suite (pytest)
├── static/
│   ├── css/
│   │   └── style.css       # Main stylesheet
│   └── js/
│       └── main.js         # Shared JavaScript utilities
└── templates/
    ├── base.html            # Base template with nav & footer
    ├── index.html           # Home page
    ├── chat.html            # AI chat interface
    ├── tickets.html         # Ticket management page
    ├── knowledge_base.html  # Knowledge base browsing page
    ├── category.html        # Individual category page
    └── 404.html             # Error page
```

## Future Enhancements

- **User Authentication**: Add login/registration for personalized support experiences
- **External AI Integration**: Connect to LLM APIs (e.g., OpenAI, Anthropic) for more sophisticated natural language understanding
- **Email Notifications**: Send automated updates when ticket status changes
- **Live Chat**: Add real-time chat with human IT support agents
- **Analytics Dashboard**: Track common issues, resolution times, and user satisfaction
- **Multi-language Support**: Translate the knowledge base for international users
- **Database Integration**: Migrate from JSON file storage to SQLite or PostgreSQL
- **Admin Panel**: Dedicated interface for IT staff to manage the knowledge base
- **Feedback System**: Track which answers are most helpful to improve the AI

## AI Tools Used

This project was developed using **Claude** (Anthropic) as the primary AI-assisted development tool. See `ai_usage_log.md` for detailed documentation of AI interactions during development.

## License

This project is developed for educational purposes as part of an AI-Assisted Software Development course.
