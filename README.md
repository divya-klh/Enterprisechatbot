# Enterprise Chatbot

## Purpose

Enterprise Chatbot is a simple, rule-based chatbot designed to answer basic
company-related questions such as greetings, services, contact details,
location, and working hours.

The project has:
- No AI or LLMs
- No external APIs
- Fully predictable behavior

This makes it easy to understand, test, and extend. It also provides a
foundation that can later be upgraded to an API-based or AI-powered chatbot.

---

## How the Chatbot Works

1. User input is taken from the terminal
2. The input is normalized (lowercase, punctuation removed)
3. The message is matched against predefined keyword rules
4. A fixed response is returned
5. If no rule matches, a default response is shown

There is **no machine learning involved**.

---

## Project Structure

enterprise-chatbot/
├── chatbot/
│   ├── chat_logic.py
│   ├── company_data.py
│   ├── response_rules.py
│   └── __init__.py
├── tests/
│   └── test_chat_logic.py
├── main.py
├── pyproject.toml
├── run_tests.sh
├── Dockerfile
├── docker-compose.yml
└── README.md

---

## Setup Instructions

```bash
git clone <your-repository-url>
cd enterprise-chatbot
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python3 main.py
```

---

## Running Tests

```bash
python3 -m pytest
./run_tests.sh
docker compose up --build
```

