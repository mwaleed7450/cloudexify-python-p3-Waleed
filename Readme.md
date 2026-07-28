# 🎯 CloudExify Python Quiz Game

A terminal-based multiple-choice quiz game built in Python, developed as
Project 3 of the CloudExify Python Summer Internship (Month 2).

| | |
|---|---|
| **Name** | [Muhammad Waleed] |
| **Registration Number** | [CX-INT-2026-PY-0248] |
| **Project** | Month 2 — Project 3 (Python Quiz Game) |
| **Language** | Python 3.x |

---

## 📖 Overview

The game pulls questions from a bank of 17 Python fundamentals questions,
shuffles them with the built-in `random` module, and runs a 10-question
round. It tracks the player's score, calculates a percentage and letter
grade, saves an all-time high score to disk, and shows a quick review of
any missed questions at the end.

## ✨ Features

- 🔀 **Randomised order** — questions are shuffled every round (`random.shuffle`)
- ✅ **Input validation** — only accepts A / B / C / D
- 📊 **Scoring & grading** — percentage score with an A–F letter grade
- 💾 **Persistent high score** — saved to and loaded from `highscore.txt`
- 📝 **End-of-round review** — recap of every question you got wrong
- 👤 **Personalised session** — greets the player by name
- 🔁 **Replay loop** — play as many rounds as you like in one session
- 🎨 **Coloured terminal output** for correct/incorrect feedback

## 🛠️ Tech Stack

- Python 3.x
- `random` (standard library — no installation required)

## 🚀 How to Run

1. Make sure Python 3 is installed:
   ```bash
   python3 --version
   ```
2. Clone this repository and move into the project folder:
   ```bash
   git clone <this-repo-url>
   cd cloudexify-python-p3-Muhammad Waleed
   ```
3. Run the game:
   ```bash
   python3 quiz_game.py
   ```
4. Enter your name, press **Enter** to start, then answer each question
   with **A**, **B**, **C**, or **D**.
5. View your score, grade, and review at the end of the round, and choose
   whether to play again.

## 📁 Project Structure

```
cloudexify-python-p3-Waleed/
├── quiz_game.py     # Main game source code
├── highscore.txt    # Auto-created after your first game (stores high score)
└── README.md        # Project documentation
```

## 🧪 Testing Checklist

| Test Case | Expected Result | Done |
|---|---|---|
| Run game — 10 questions shown | Questions in random order | ☐ |
| Run again — different order | Questions shuffled differently | ☐ |
| Enter an invalid letter (e.g. E) | Error message, prompted again | ☐ |
| Answer all correctly | Score 10/10, Grade A | ☐ |
| Answer all wrong | Score 0/10, Grade F | ☐ |
| Beat previous high score | "New high score" message shown | ☐ |
| Play again after finishing | New round starts fresh | ☐ |
| Choose not to play again | Goodbye message, program exits | ☐ |

## 📸 Screenshots

_Add at least 2 screenshots of the running program here._

## 📄 License

This project was created for educational purposes as part of the
CloudExify Python Summer Internship 2026.