# issue-tracker-api
A portfolio-ready backend project built with FastAPI. Implements an issue tracker with JWT auth, CRUD APIs, SQLAlchemy, and background jobs. Designed to showcase modern API design, database integration, and deployment best practices.

## Dev
First - We need to run the docker compose which includes the DB:
```bash
docker compose up -d
```

Then,
```bash
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
