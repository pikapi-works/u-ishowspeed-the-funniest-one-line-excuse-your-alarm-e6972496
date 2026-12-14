"""The Funniest One-Line Excuse Your Alarm Clock Gave (200 chars max).

Craft notes: brief wants the alarm clock's own voice — snooze
buttons, 7 A.M. dread, being thrown across the room — with a sharp
twist. So the clock pleads its case like an employee with a record:
it DID ring at 7, it endured nine snoozes and name-calling and a
wall, and the verdict is self-respect. Nine is the exact, damning
count; "respect itself" gives a plastic clock a dignity arc in four
words. Deterministic single line, English, under the cap.
"""
import os

# Revision pass: nine snoozes, not "many" — an alarm clock keeps
# count the way employees keep receipts. The wall throw is the
# brief's own image, kept; the dignity verdict replaces an earlier
# battery joke, which blamed hardware instead of the relationship.
ENTRY = (
    "I did ring at 7. You snoozed me nine times, called me names, and "
    "threw me at the wall — at some point a clock has to respect itself."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
