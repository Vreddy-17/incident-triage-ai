from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from prometheus_fastapi_instrumentator import Instrumentator
from prometheus_client import Counter

from database import load_tickets
import joblib
from search import search_ticket


# Load trained ML model
priority_model = joblib.load("../ml/models/priority_model.pkl")


app = FastAPI()


# ==============================
# CUSTOM INCIDENT METRICS
# ==============================

incidents_analyzed = Counter(
    "incidents_analyzed_total",
    "Total number of incidents analyzed"
)

p1_incidents = Counter(
    "p1_incidents_total",
    "Total number of P1 incidents"
)

p2_incidents = Counter(
    "p2_incidents_total",
    "Total number of P2 incidents"
)

p3_incidents = Counter(
    "p3_incidents_total",
    "Total number of P3 incidents"
)


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Enable Prometheus metrics
Instrumentator().instrument(app).expose(app)


# Home
@app.get("/")
def home():
    return {
        "message": "Incident Triage AI is running successfully!"
    }


# Get all tickets
@app.get("/tickets")
def get_tickets():
    tickets = load_tickets()
    return tickets.to_dict(orient="records")


# Search for similar ticket
@app.get("/search/{issue}")
def search(issue: str):
    return search_ticket(issue)


# Predict priority using ML model
@app.get("/predict/{issue}")
def predict_priority(issue: str):

    prediction = priority_model.predict([issue])[0]

    return {
        "issue": issue,
        "predicted_priority": prediction
    }


# Complete incident analysis
@app.get("/analyze/{issue}")
def analyze_incident(issue: str):

    # Find similar past ticket
    search_result = search_ticket(issue)

    # Predict priority using trained ML model
    predicted_priority = priority_model.predict([issue])[0]

    # Update metrics
    incidents_analyzed.inc()

    if predicted_priority == "P1":
        p1_incidents.inc()

    elif predicted_priority == "P2":
        p2_incidents.inc()

    elif predicted_priority == "P3":
        p3_incidents.inc()

    return {
        "issue": issue,
        "predicted_priority": predicted_priority,
        "search_result": search_result
    }