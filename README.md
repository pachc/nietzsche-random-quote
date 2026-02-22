# Nietzsche Random Quote Generator

Generate one random quote from Nietzsche each time you run the program.
Designed for philosophy lovers and English/Chinese learners.

---

## ✨ Features

* Random Nietzsche quote
* Support English / Chinese / Both
* Lightweight and fast
* Beginner-friendly Python structure

---

## 🚀 Usage

Run from project root:

```bash
python -m src.nietzsche_quote.cli
```

Show only English:

```bash
python -m src.nietzsche_quote.cli --lang en
```

Show only Chinese:

```bash
python -m src.nietzsche_quote.cli --lang zh
```

Show both languages:

```bash
python -m src.nietzsche_quote.cli --both
```

---

## 📁 Project Structure

```
.
├── data/
│    └── ManAloneWithHimself.txt
├── src/
│    └── nietzsche_quote/
│       ├── loader.py
│       ├── randomizer.py
│       ├── cli.py
│       └── main.py
├── requirement.py
└── README.md
```

---

## 🧠 Motivation

Built as a small Python practice project combining:

* file processing
* modular design
* CLI interface

---

## 📜 License

MIT
