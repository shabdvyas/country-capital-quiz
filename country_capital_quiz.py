#!/usr/bin/env python3
"""Country Capital Quiz - test (or learn) world capitals in the terminal.

Offline sample data: 30 countries. Default mode prints a study sheet and
a 5-question sample quiz with answers; use --play for an interactive quiz.
"""
import argparse
import random

CAPITALS = {
    "India": "New Delhi", "France": "Paris", "Japan": "Tokyo",
    "Australia": "Canberra", "Canada": "Ottawa", "Brazil": "Brasilia",
    "Egypt": "Cairo", "Germany": "Berlin", "Italy": "Rome",
    "Spain": "Madrid", "Russia": "Moscow", "China": "Beijing",
    "United Kingdom": "London", "United States": "Washington, D.C.",
    "Mexico": "Mexico City", "Argentina": "Buenos Aires",
    "South Africa": "Pretoria", "Kenya": "Nairobi", "Thailand": "Bangkok",
    "Indonesia": "Jakarta", "Turkey": "Ankara", "Iran": "Tehran",
    "Pakistan": "Islamabad", "Nepal": "Kathmandu", "Sri Lanka": "Colombo",
    "Vietnam": "Hanoi", "South Korea": "Seoul", "Greece": "Athens",
    "Portugal": "Lisbon", "Netherlands": "Amsterdam",
}

def play(n, seed=None):
    rng = random.Random(seed)
    items = list(CAPITALS.items())
    rng.shuffle(items)
    questions = items[:n]
    score = 0
    for i, (country, capital) in enumerate(questions, 1):
        ans = input(f"Q{i}. Capital of {country}? ").strip()
        if ans.lower() == capital.lower():
            print("  Correct!")
            score += 1
        else:
            print(f"  Wrong - it is {capital}.")
    print(f"\nScore: {score}/{len(questions)}")
    if score == len(questions):
        print("Perfect score! Geography star.")
    elif score >= len(questions) // 2:
        print("Good job - keep practising!")
    else:
        print("Keep studying the list below and try again.")

def study_sheet():
    print("Country -> Capital (study sheet)")
    for country in sorted(CAPITALS):
        print(f"  {country:<16} {CAPITALS[country]}")

def sample_quiz(n=5):
    rng = random.Random(42)  # fixed seed so the demo is reproducible
    items = list(CAPITALS.items())
    rng.shuffle(items)
    print(f"Sample quiz - {n} questions (answers shown):")
    for i, (country, capital) in enumerate(items[:n], 1):
        print(f"  Q{i}. Capital of {country}?  -> {capital}")

def main():
    p = argparse.ArgumentParser(description="Country Capital Quiz")
    p.add_argument("--play", action="store_true", help="Play an interactive quiz")
    p.add_argument("--questions", type=int, default=5, help="Number of questions (default 5)")
    p.add_argument("--seed", type=int, default=None, help="Random seed for --play")
    args = p.parse_args()
    if args.play:
        print(f"Country Capital Quiz - {args.questions} questions. Good luck!\n")
        play(args.questions, args.seed)
        return
    sample_quiz(args.questions)
    print()
    study_sheet()
    print("\nTry: python3 country_capital_quiz.py --play")

if __name__ == "__main__":
    main()
