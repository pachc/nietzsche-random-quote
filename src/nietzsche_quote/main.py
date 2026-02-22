from loader import load_quotes
from randomizer import get_random_quote

def main():
    quotes = load_quotes()
    quote = get_random_quote(quotes)

    if quote:
        print("\nNietzsche says:\n")
        print(f"Chinese: {quote['zh']}")
        print(f"English: {quote['en']}")
        print()
    else:
        print("No quotes found.")

if __name__ == "__main__":
    main()
