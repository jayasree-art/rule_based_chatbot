# RuleBot — Rule-Based AI Chatbot

A simple, beginner-friendly chatbot built entirely with Python's core
control-flow tools (`if` / `elif` / `else` and `while`). This project is
**Project 1** of the DecodeLabs Industrial Training Kit (Artificial
Intelligence track, Batch 2026), and serves as the foundational milestone
before moving on to probabilistic / generative AI systems.

## 📌 Project Overview

Modern AI systems (like large language models) are powerful but
probabilistic — their outputs aren't always predictable. Before learning
to manage that kind of complexity, every AI engineer should first master
**deterministic logic**: simple, explicit, traceable rules where every
input maps to a clearly defined output.

RuleBot demonstrates this concept. It listens for user messages in a
continuous loop, cleans up the text it receives, checks it against a set
of hand-written rules, and responds with a matching reply. There is no
machine learning involved — every response comes from a plain `if-elif-else`
chain, making the program 100% predictable and easy to debug.

## ✨ Features

- **Continuous conversation loop** — the chatbot keeps running using a
  `while True` loop until the user chooses to exit.
- **Input sanitization** — all user input is converted to lowercase and
  stripped of extra whitespace, so `"Hello"`, `"HELLO "`, and `"hello"`
  are all treated the same way.
- **Greeting detection** — recognizes `hello`, `hi`, and `hey`.
- **Question handling** — responds to:
  - `how are you`
  - `what is your name`
  - `help` (lists available commands)
- **Exit commands** — gracefully ends the chat on `bye`, `exit`, or `quit`.
- **Fallback response** — if the bot doesn't recognize the input, it
  replies politely instead of crashing or staying silent.
- **Fully commented source code** — every section of `chatbot.py` is
  explained with comments, making it ideal for beginners and internship
  submissions.

## 📂 Project Structure

```
rule_based_chatbot/
│
├── chatbot.py          # Main chatbot program (entry point)
├── requirements.txt    # Project dependencies (none required)
└── README.md            # Project documentation (this file)
```

## 🛠 Installation Steps

This project has **no external dependencies** — it only uses Python's
built-in standard library.

1. **Install Python 3.6 or higher**, if you don't already have it.
   Check your version with:
   ```bash
   python3 --version
   ```

2. **Download / extract this project folder** to your computer.

3. **(Optional) Install requirements** — included for good practice,
   even though it's currently empty:
   ```bash
   pip install -r requirements.txt
   ```

## ▶️ Usage Instructions

1. Open a terminal and navigate into the project folder:
   ```bash
   cd rule_based_chatbot
   ```

2. Run the chatbot:
   ```bash
   python3 chatbot.py
   ```

3. Start chatting! Try typing things like:
   ```
   You: hello
   You: how are you
   You: what is your name
   You: help
   You: bye
   ```

4. To end the conversation at any time, type `bye`, `exit`, or `quit`.

## 🚀 Ideas for Extending This Project

This project is intentionally simple so you can build on it. Try:
- Adding more greetings or topics (e.g. jokes, weather small talk).
- Using nested `if` statements for smarter, multi-part responses.
- Giving the bot a unique personality or name.
- Storing chat history to a file.
- Refactoring the rules into a dictionary with `.get()` for faster lookups
  once you're comfortable with the `if-else` version (a great next-step
  exercise in algorithmic efficiency).

## 🏷 Credits

Built as part of the **DecodeLabs Industrial Training Kit — Artificial
Intelligence, Batch 2026, Project 1: Rule-Based AI Chatbot**.

- 🌎 www.decodelabs.tech
- ✉ decodelabs.tech@gmail.com
