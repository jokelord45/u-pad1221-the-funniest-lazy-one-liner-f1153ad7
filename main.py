"""Lazy line: reminders need an appointment to disappoint me (gate: 1-200 chars)."""
import os

ENTRY = "I put my phone on Do Not Disturb so even my reminders have to make an appointment to disappoint me."
LIMIT = 200
assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)


def main():
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
