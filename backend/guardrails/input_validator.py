import re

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

    return True, user_query
