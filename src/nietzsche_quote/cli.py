#!/usr/bin/env python

import argparse

from src.nietzsche_quote.loader import load_quotes
from src.nietzsche_quote.randomizer import get_random_quote

def parse_args():
    parser = argparse.ArgumentParser(
        description="Get a random Nietzsche quote."
        )
    
    parser.add_argument(
        "--lang",
        choices=["zh", "en"],
        help = "Show only one language "
        "(zh for Chinese, en for English).",
    )

    parser.add_argument(
        "--both",
        action="store_true",
        help="Show both Chinese and English quotes.",
    )

    return parser.parse_args()

def main():
    args = parse_args()
    quotes = load_quotes()
    quote = get_random_quote(quotes)

    if not quote:
        print("No quotes found.")
        return

    print("\nNietzsche says:\n")

    if args.lang == "en":
        print(quote["en"])

    elif args.lang == "zh":
        print(quote["zh"])
    
    else:
        print(f"Chinese: {quote['zh']}")
        print(f"English: {quote['en']}")

if __name__ == "__main__":
    main()
