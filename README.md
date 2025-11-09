# Shrusti Chat Portal (Assignment)

This repository is generated automatically. It contains a Django REST backend and a React frontend skeleton implementing:
- Real-time chat (simple polling) + AI replies
- Conversation storage & summarization
- Simple semantic search (embeddings wrapper) and Q/A endpoint

## Quick steps after unzip
1. Backend:
   - Copy `backend/.env.example` to `backend/.env` and fill `OPENAI_API_KEY`.
   - Create a python venv: `python -m venv venv && source venv/bin/activate`
   - `pip install -r backend/requirements.txt`
   - Run migrations: `cd backend && python manage.py migrate`
   - Start server: `python manage.py runserver`

2. Frontend:
   - `cd frontend`
   - `npm install`
   - `npm run start` (vite)

API base: `http://localhost:8000/api/`

## Notes
- The project uses OpenAI by default. Set your key in backend/.env.
- docker-compose.yml is included for convenience to run postgres + backend + frontend if you prefer.
## ✅ Project Output

Below are screenshots from the running system:

![Backend Output](docs/screenshots/backend_output.png)
![Chat Example](docs/screenshots/chat_reply.png)
![Summary Screen](docs/screenshots/summary.png)


