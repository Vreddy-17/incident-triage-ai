import pandas as pd
import joblib
import mlflow
import mlflow.sklearn
from pathlib import Path

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression


# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "tickets.csv"
MODEL_PATH = BASE_DIR / "ml" / "models" / "priority_model.pkl"


# Load dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print(f"Total tickets: {len(df)}")


# Input and target
X = df["Ticket"]
y = df["Priority"]


# Create ML model
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])


# MLflow experiment
mlflow.set_experiment("Incident Triage Priority")


# Train and track model
with mlflow.start_run():

    print("Training model...")

    model.fit(X, y)

    accuracy = model.score(X, y)

    print(f"Training accuracy: {accuracy:.2f}")

    # Log parameters
    mlflow.log_param("model", "Logistic Regression")
    mlflow.log_param("vectorizer", "TF-IDF")
    mlflow.log_param("total_tickets", len(df))

    # Log metric
    mlflow.log_metric("accuracy", accuracy)

    # Log model to MLflow
    mlflow.sklearn.log_model(
        model,
        name="priority_model"
    )


# Save model locally
MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)

joblib.dump(model, MODEL_PATH)

print("Model saved successfully!")
print(f"Model location: {MODEL_PATH}")