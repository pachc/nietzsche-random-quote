from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DTDA_FILE = BASE_DIR / "data" / "ManAloneWithHimself.txt"

def load_quotes():
    quotes = []
    with open(DTDA_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            
            if not line:
                continue

            parts = line.split("\t")
            if len(parts) != 2:
                continue

            zh, en = parts
            quotes.append({"zh": zh, "en": en})
    return quotes
