import re
import pandas as pd
from sentence_transformers import SentenceTransformer, util

# Semantic model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Load existing IT ticket database
TICKETS_PATH = "../data/tickets.csv"
tickets = pd.read_csv(TICKETS_PATH)

# The incident descriptions are stored in the Ticket column
text_column = "Ticket"

# Remove empty values
ticket_examples = (
    tickets[text_column]
    .dropna()
    .astype(str)
    .tolist()
)

# Create embeddings from the real IT tickets
TICKET_EMBEDDINGS = model.encode(
    ticket_examples,
    convert_to_tensor=True,
    normalize_embeddings=True
)


def validate_input(user_query):

    # Remove extra spaces
    user_query = user_query.strip()

    # Rule 1: Empty input
    if not user_query:
        return False, "Please enter an incident description."

    # Rule 2: Maximum length
    if len(user_query) > 500:
        return False, "Incident description is too long."

    # Rule 3: Special character spam
    if re.fullmatch(r'[^a-zA-Z0-9\s]+', user_query):
        return False, "Invalid incident description."

    # Rule 4: Numbers only
    if user_query.isdigit():
        return False, "Incident description cannot contain only numbers."

    # Rule 5: Minimum two words
    if len(user_query.split()) < 2:
        return False, "Please enter a more descriptive incident."

    # Rule 6: Semantic IT relevance
    query_embedding = model.encode(
        user_query,
        convert_to_tensor=True,
        normalize_embeddings=True
    )

    similarities = util.cos_sim(
        query_embedding,
        TICKET_EMBEDDINGS
    )[0]

    best_score = float(similarities.max())

    print(f"IT relevance score: {best_score:.3f}")

    # Reject unrelated input
    if best_score < 0.40:
        return False, (
            "This input appears to be unrelated to IT support. "
            "Please describe an IT or technical issue."
        )

    return True, user_query