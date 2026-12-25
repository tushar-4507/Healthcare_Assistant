# Healthcare Assistant

React + FastAPI + MongoDB + FAISS + Groq.

## Structure
```
Backend/
  app/
    main.py        app setup
    core/          settings, database, security
    routes/        auth, conversations, chat
    services/      rag, safety
    schemas.py
  scripts/build_index.py
  data/
Frontend/
```

## Run (macOS)
```bash
cd Backend
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
cp -n .env.example .env        # add your keys
python scripts/build_index.py  # skips work only if you copied an old index
uvicorn app.main:app --reload --port 8000
```
Second terminal: see Frontend/README.md.

Emergency detection is a keyword list and can miss cases. It is not a medical safety system.
