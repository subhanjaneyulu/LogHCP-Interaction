# AI First CRM – HCP Interaction Module

This project is an AI-powered CRM application built for logging Healthcare Professional (HCP) interactions. Instead of manually filling out every field, users can describe the interaction in natural language through an AI assistant. The application extracts important details using an LLM and automatically fills the interaction form.

The project was developed using React, FastAPI, LangGraph, Groq LLM, and MySQL as part of an AI-first CRM assignment.

---

## Features

- Log HCP interactions using an AI chat assistant
- Automatic extraction of structured interaction details
- Auto-fill CRM interaction form
- AI-generated follow-up recommendations
- Validation of important interaction fields
- Healthcare-focused interaction workflow
- Clean and responsive user interface

---

## Tech Stack

### Frontend

- React.js
- Redux Toolkit
- Tailwind CSS
- Axios
- Lucide React

### Backend

- Python
- FastAPI
- LangGraph
- LangChain
- Groq LLM (Gemma2-9B)

### Database

- MySQL

---

## Project Structure

```
AI-HCP-CRM
│
├── frontend
│   ├── components
│   ├── pages
│   ├── redux
│   ├── services
│   └── utils
│
├── backend
│   ├── api
│   ├── agents
│   ├── core
│   ├── graph
│   ├── models
│   ├── prompts
│   ├── schemas
│   ├── services
│   ├── tools
│   └── main.py
│
└── README.md
```

---

## How It Works

1. The user enters interaction details through the AI Assistant.
2. The message is sent to the FastAPI backend.
3. LangGraph executes the workflow.
4. Groq LLM extracts structured information from the conversation.
5. The extracted data is validated.
6. AI generates follow-up suggestions.
7. The frontend automatically populates the interaction form.

---

## LangGraph Workflow

```
User Prompt
      │
      ▼
Extract Interaction
      │
      ▼
Validate Data
      │
      ▼
Generate Follow-up
      │
      ▼
Finalize Response
      │
      ▼
Populate Form
```

---

## AI Tools

This project includes five LangGraph tools:

- Log Interaction
- Edit Interaction
- Search HCP
- Summarize Interaction
- Generate Follow-up

These tools simulate common activities performed by medical representatives while managing HCP interactions.

---

## Running the Project

### Backend

```bash
cd backend

uv venv
uv sync

uvicorn main:app --reload
```

Backend:

```
http://127.0.0.1:8000
```

Swagger:

```
http://127.0.0.1:8000/docs
```

---

### Frontend

```bash
cd frontend

npm install
npm run dev
```

Frontend:

```
http://localhost:5173
```

---

## Screenshots

You can add screenshots here after running the application.

- Home Screen
- AI Assistant
- Interaction Form
- Auto-populated Form
- Swagger API

---

## Future Improvements

Some features that can be added in the future:

- Voice note summarization
- Database history for interactions
- Authentication and authorization
- Dashboard with analytics
- Calendar reminders
- Email follow-up automation
- Multi-agent workflow

---

## Author

**Subhanjaneyulu Kallagandla**

GitHub:
https://github.com/subhanjaneyulu

LinkedIn:
https://www.linkedin.com/in/subhanjantech
