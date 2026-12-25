# Healthcare Assistant

An AI chatbot that answers health questions in simple English, Hindi or Marathi. It uses retrieval-augmented generation (RAG): it first searches medical documents, then writes an answer using what it found.

> **Disclaimer:** This project is for learning and education purpose only. It does not diagnose illness or replace a doctor. In an emergency in India, call **112**.

## Features

- Signup and login with mobile number and password
- Saved chat history
- Answers that appear word by word
- Sources listed under answers
- Emergency warning based on keywords
- English, Hindi and Marathi replies
- Voice input (depends on browser support)

## Tech stack

| Part | Technology |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | FastAPI (Python) |
| Database | MongoDB (users, conversations, messages) |
| Vector store | FAISS |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 |
| Language model | Groq (`openai/gpt-oss-20b` by default) |
| Authentication | JWT in an HttpOnly cookie, Argon2 password hashing |

## How it works

1. The user asks a question.
2. The backend checks it for emergency keywords.
3. The language model rewrites it as a short English search query.
4. FAISS finds the 3 closest text chunks.
5. The model writes a simple answer in the user's language, and it is streamed to the screen.

## Project structure

```
Healthcare_Assistant-main/
├── Backend/
│   ├── app/
│   │   ├── main.py            # App setup
│   │   ├── schemas.py         # Request models
│   │   ├── core/              # Settings, database, security
│   │   ├── routes/            # Auth, conversations, chat
│   │   └── services/          # RAG and emergency detection
│   ├── scripts/build_index.py # Builds the FAISS index
│   ├── data/                  # Medical documents
│   ├── vectorstore/           # FAISS index (generated or copied)
│   └── requirements.txt
└── Frontend/
    └── src/
```

## Setup

The commands below are for macOS and Linux. **On Windows (PowerShell)**, create and activate the environment with `py -m venv venv` and `venv\Scripts\activate`, and use `copy` instead of `cp -n` (only if `.env` does not exist yet).

### Requirements

- Python 3.12 or 3.13
- Node.js (current LTS)
- MongoDB (local or Atlas)
- A [Groq API key](https://console.groq.com/keys)

### Backend

```bash
cd Backend
python3 -m venv venv
source venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
```

Edit `Backend/.env`:

| Variable | Meaning |
|---|---|
| `GROQ_API_KEY` | Your Groq key (required) |
| `MONGODB_URI` | MongoDB connection string (required) |
| `JWT_SECRET` | Random text of at least 32 characters (required) |
| `MONGODB_DB_NAME` | Default `healthcare_assistant` |
| `GROQ_MODEL` | Default `openai/gpt-oss-20b` |
| `FRONTEND_URL` | Default `http://localhost:5173` |

Build the index if `vectorstore/db_faiss` does not exist (this can take a long time):

```bash
python scripts/build_index.py
```

Start the server:

```bash
python -m uvicorn app.main:app --reload --port 8000
```

### Frontend

In a second terminal:

```bash
cd Frontend
npm install
cp -n .env.example .env
npm run dev
```

Open http://localhost:5173.

| Variable | Meaning |
|---|---|
| `VITE_API_URL` | `http://localhost:8000` |
| `VITE_WEB3FORM_ACCESS_KEY` | Needed only for the contact form |

## API

| Method | Path | Purpose |
|---|---|---|
| POST | `/auth/signup` | Create an account |
| POST | `/auth/login` | Log in |
| GET | `/auth/me` | Current user |
| POST | `/auth/logout` | Log out |
| GET, POST | `/conversations` | List or create chats |
| GET | `/conversations/{id}/messages` | Chat messages |
| DELETE | `/conversations/{id}` | Delete a chat |
| POST | `/chat` | Ask a question (streams NDJSON) |

## Troubleshooting

| Problem | Fix |
|---|---|
| `No module named 'fastapi'` | Activate `venv` and install with `python -m pip` |
| Cannot open `index.faiss` | Copy your old `vectorstore` folder or build the index |
| MongoDB timeout or `Broken pipe` | Check your network, VPN and Atlas IP access list |
| Login does not stay | Use `localhost`, not `127.0.0.1`, in the browser and `VITE_API_URL` |

## Limitations

- Emergency detection uses a keyword list, so it can miss cases or give false warnings.
- Answers can be wrong, including translations.
- Listed sources are the documents retrieved, not proof that every sentence is supported.
- It is not ready for real patient use: it lacks login rate limiting and a full privacy review.

## Future improvements

- Report upload and explanation
- Nearby hospital finder
- Answer feedback buttons
- A test set to measure retrieval and answer quality
- Cloud deployment
