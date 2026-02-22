import random

def get_random_quote(quotes):
    """Returns a random quote from the provided list of quotes."""
    if not quotes:
        return "No quotes available."
    return random.choice(quotes)
