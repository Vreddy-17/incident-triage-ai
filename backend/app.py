from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from database import load_tickets
from search import search_ticket

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "Incident Triage AI is running successfully!"}

@app.get("/tickets")
def get_tickets():
    tickets = load_tickets()
    return tickets.to_dict(orient="records")

@app.get("/search/{issue}")
def search(issue: str):
    return search_ticket(issue)