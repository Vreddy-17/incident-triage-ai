from guardrails.input_validator import validate_input
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from database import load_tickets
from groq import Groq
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Groq
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load tickets
tickets = load_tickets()

# Convert ticket descriptions into embeddings
embeddings = model.encode(tickets["Ticket"].tolist())

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(embeddings))


def search_ticket(user_issue):
    # Guardrail: Validate user input
    is_valid, result = validate_input(user_issue)

    if not is_valid:
        return {
            "error": result
        }

    user_issue = result
    # Convert user query into embedding
    query_embedding = model.encode([user_issue])

    # Search nearest ticket
    distances, indices = index.search(np.array(query_embedding), k=1)

    best_match = tickets.iloc[indices[0][0]]

    prompt = f"""
You are an expert IT Support Engineer.

User Issue:
{user_issue}

Most Similar Past Incident:
Ticket: {best_match['Ticket']}
Priority: {best_match['Priority']}
Category: {best_match['Category']}
Previous Resolution: {best_match['Resolution']}

Provide:

1. Root Cause

2. Step-by-step Troubleshooting

3. Recommended Resolution

4. Prevention Tips
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        "matched_ticket": best_match.to_dict(),
        "ai_solution": response.choices[0].message.content
    }