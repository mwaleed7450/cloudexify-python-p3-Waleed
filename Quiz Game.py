from __future__ import annotations

import random
from typing import Dict, List, Tuple

HIGH_SCORE_FILE = "highscore.txt"
QUESTIONS_PER_ROUND = 10



class Colour:
    GREEN = "\033[92m"
    RED = "\033[91m"
    CYAN = "\033[96m"
    YELLOW = "\033[93m"
    BOLD = "\033[1m"
    RESET = "\033[0m"


# --------------------------------------------------------------------------- #
# Question bank
# --------------------------------------------------------------------------- #
QUESTIONS: List[Dict] = [
    {
        "question": "What is the output of: print(2 ** 3)?",
        "options": {"A": "6", "B": "8", "C": "9", "D": "23"},
        "answer": "B",
    },
    {
        "question": "Which keyword defines a function?",
        "options": {"A": "function", "B": "define", "C": "def", "D": "func"},
        "answer": "C",
    },
    {
        "question": "What data type is: x = [1, 2, 3]?",
        "options": {"A": "tuple", "B": "dict", "C": "string", "D": "list"},
        "answer": "D",
    },
    {
        "question": "How do you get user input?",
        "options": {"A": "get()", "B": "input()", "C": "read()", "D": "scan()"},
        "answer": "B",
    },
    {
        "question": "What does len([1, 2, 3, 4]) return?",
        "options": {"A": "3", "B": "5", "C": "4", "D": "0"},
        "answer": "C",
    },
    {
        "question": "Which loop runs while a condition is True?",
        "options": {"A": "for", "B": "while", "C": "if", "D": "do"},
        "answer": "B",
    },
    {
        "question": "How do you create a comment in Python?",
        "options": {"A": "//", "B": "/**/", "C": "#", "D": "--"},
        "answer": "C",
    },
    {
        "question": "What does print(type(3.14)) output?",
        "options": {"A": "int", "B": "float", "C": "str", "D": "num"},
        "answer": "B",
    },
    {
        "question": "How do you open a file for reading?",
        "options": {
            "A": "open('f','w')",
            "B": "open('f','a')",
            "C": "open('f','r')",
            "D": "open('f','x')",
        },
        "answer": "C",
    },
    {
        "question": "What is output of: print('Hello'[0])?",
        "options": {"A": "Hello", "B": "H", "C": "e", "D": "0"},
        "answer": "B",
    },
    {
        "question": "Which statement is used for conditional branching?",
        "options": {"A": "loop", "B": "if", "C": "def", "D": "class"},
        "answer": "B",
    },
    {
        "question": "What does range(5) generate?",
        "options": {"A": "1 to 5", "B": "0 to 4", "C": "0 to 5", "D": "1 to 4"},
        "answer": "B",
    },
    {
        "question": "Which method adds an item to the end of a list?",
        "options": {"A": "add()", "B": "push()", "C": "append()", "D": "insert()"},
        "answer": "C",
    },
    {
        "question": "What is the result of: 10 % 3?",
        "options": {"A": "3", "B": "1", "C": "0", "D": "10"},
        "answer": "B",
    },
    {
        "question": "Which symbol is used for exponentiation in Python?",
        "options": {"A": "^", "B": "**", "C": "//", "D": "%%"},
        "answer": "B",
    },
    {
        "question": "What does the strip() string method do?",
        "options": {
            "A": "Removes whitespace from ends",
            "B": "Reverses the string",
            "C": "Converts to uppercase",
            "D": "Splits the string",
        },
        "answer": "A",
    },
    {
        "question": "Which keyword is used to handle exceptions?",
        "options": {"A": "catch", "B": "except", "C": "error", "D": "handle"},
        "answer": "B",
    },
]


# --------------------------------------------------------------------------- #
# Core gameplay
# --------------------------------------------------------------------------- #
def ask_question(question_data: Dict, q_number: int, total: int) -> Tuple[bool, str]:
    """Display one question, collect a validated answer, and report the result.

    Returns:
        A tuple of (is_correct, correct_option_letter).
    """
    print(f"\n{Colour.CYAN}Question {q_number} of {total}{Colour.RESET}")
    print("-" * 40)
    print(question_data["question"])
    print()

    for letter, option in question_data["options"].items():
        print(f"  {letter}) {option}")
    print()

    while True:
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        if answer in ("A", "B", "C", "D"):
            break
        print(f"{Colour.YELLOW}Please enter A, B, C, or D only!{Colour.RESET}")

    correct = question_data["answer"]
    if answer == correct:
        print(f"{Colour.GREEN}Correct! Well done.{Colour.RESET}")
        return True, correct

    correct_text = question_data["options"][correct]
    print(f"{Colour.RED}Wrong. Correct answer was {correct}) {correct_text}{Colour.RESET}")
    return False, correct


def get_grade(score: int, total: int) -> Tuple[str, str]:
    """Convert a raw score into a letter grade and feedback message."""
    percentage = (score / total) * 100
    if percentage >= 90:
        return "A", "Excellent! Outstanding performance!"
    if percentage >= 80:
        return "B", "Great job! Very good performance!"
    if percentage >= 70:
        return "C", "Good. You passed with decent marks."
    if percentage >= 60:
        return "D", "You passed, but there's room to improve."
    return "F", "You did not pass this round. Keep practicing!"


def show_results(score: int, total: int) -> None:
    """Print a formatted summary of the round's outcome."""
    percentage = (score / total) * 100
    grade, message = get_grade(score, total)

    print("\n" + "=" * 40)
    print(f"{Colour.BOLD}          QUIZ COMPLETED!{Colour.RESET}")
    print("=" * 40)
    print(f"  Score      : {score} / {total}")
    print(f"  Percentage : {percentage:.1f}%")
    print(f"  Grade      : {grade}")
    print(f"  Result     : {message}")
    print("=" * 40)


def show_review(missed: List[Dict]) -> None:
    """Show a quick recap of every question the player got wrong."""
    if not missed:
        print(f"\n{Colour.GREEN}Perfect round — no mistakes to review!{Colour.RESET}")
        return

    print(f"\n{Colour.YELLOW}Review — questions you missed:{Colour.RESET}")
    for i, item in enumerate(missed, 1):
        correct_letter = item["answer"]
        correct_text = item["options"][correct_letter]
        print(f"  {i}. {item['question']}")
        print(f"     Correct answer: {correct_letter}) {correct_text}")


# --------------------------------------------------------------------------- #
# High score persistence
# --------------------------------------------------------------------------- #
def load_high_score() -> int:
    """Read the saved high score from disk, defaulting to 0 if unavailable."""
    try:
        with open(HIGH_SCORE_FILE, "r", encoding="utf-8") as f:
            return int(f.read().strip())
    except (FileNotFoundError, ValueError):
        return 0


def save_high_score(score: int) -> bool:
    """Persist a new high score if it beats the current record.

    Returns:
        True if a new high score was set, False otherwise.
    """
    if score > load_high_score():
        with open(HIGH_SCORE_FILE, "w", encoding="utf-8") as f:
            f.write(str(score))
        print(f"{Colour.BOLD}{Colour.GREEN}New high score: {score}!{Colour.RESET}")
        return True
    return False


# --------------------------------------------------------------------------- #
# Game orchestration
# --------------------------------------------------------------------------- #
def play_quiz(player_name: str) -> None:
    """Run a single round of the quiz for the given player."""
    questions = QUESTIONS.copy()
    random.shuffle(questions)
    round_questions = questions[:QUESTIONS_PER_ROUND]

    score = 0
    total = len(round_questions)
    high_score = load_high_score()
    missed_questions: List[Dict] = []

    print("=" * 40)
    print(f"{Colour.BOLD}   CLOUDEXIFY PYTHON QUIZ GAME{Colour.RESET}")
    print("=" * 40)
    print(f"  Player     : {player_name}")
    print(f"  Questions  : {total}")
    print(f"  High Score : {high_score}")
    print("  Answer with A, B, C, or D")
    print("=" * 40)
    input("  Press Enter to start...")

    for i, question in enumerate(round_questions, 1):
        is_correct, _ = ask_question(question, i, total)
        if is_correct:
            score += 1
        else:
            missed_questions.append(question)

    show_results(score, total)
    show_review(missed_questions)
    save_high_score(score)


def main() -> None:
    """Entry point: greet the player and loop through rounds until they quit."""
    print(f"{Colour.CYAN}Welcome to the CloudExify Python Quiz!{Colour.RESET}")
    player_name = input("Enter your name: ").strip() or "Player"

    while True:
        play_quiz(player_name)
        print()
        again = input("Play again? (yes/no): ").strip().lower()
        if again not in ("yes", "y"):
            print(f"Thanks for playing, {player_name}! Goodbye!")
            break


if __name__ == "__main__":
    main()