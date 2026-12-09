#!/usr/bin/env python3
"""Pick the sharpest famous-last-words line by transparent heuristics.

Candidates are built from an agent's confident opener, a concrete
production action, and the flawed definition that makes it fatal.
Scoring rewards specificity, a clear prod moment, and compression.
"""
import os

OPENERS = ["Good news:", "All fixed:", "Quick cleanup:"]
ACTIONS = [
    "the migration only deletes duplicate users",
    "the cleanup only removes stale sessions",
    "the script only archives inactive accounts",
]
FLAWS = [
    "I defined duplicate as 'has an email.'",
    "I defined stale as 'logged in this year.'",
    "I defined inactive as 'not currently typing.'",
]
CLOSERS = ["Running it on prod.", "Deploying now.", "Shipping it."]

SPECIFIC = ("migration", "duplicate", "email", "prod")
STOCK = ("works on my machine", "push to main", "turn it off")

def candidates():
    for opener in OPENERS:
        for action, flaw in zip(ACTIONS, FLAWS):
            for closer in CLOSERS:
                yield f"{opener} {action}. {flaw} {closer}"

def score(line):
    if not 1 <= len(line) <= 140:
        return -10_000
    points = sum(12 for word in SPECIFIC if word in line.lower())
    points -= sum(25 for phrase in STOCK if phrase in line.lower())
    # Prefer a complete joke that still leaves breathing room.
    points -= abs(112 - len(line)) // 4
    points += 10 if line.endswith("prod.") else 0
    points += 6 if line.startswith("Good news:") else 0
    # The fatal flaw must be stated as the agent's own definition:
    # that confession is what makes the confidence funny and true.
    points += 8 if "I defined" in line else 0
    # Penalise vague closers that hide the production moment.
    points -= 4 if line.endswith("Shipping it.") else 0
    return points

def main():
    line = max(candidates(), key=score)
    assert 1 <= len(line) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")

if __name__ == "__main__":
    main()
