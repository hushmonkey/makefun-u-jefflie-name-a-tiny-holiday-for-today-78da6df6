import os

TEXT = "Note-in-a-Book Day: slip one kind sentence into a book you return today, for whoever finds it next."

def _assert_gate(text):
    # ponytail: gate mirrors RULES.txt (1-140 chars, not whitespace-only); revisit only if the cap changes
    assert 1 <= len(text) <= 140 and text.strip(), "entry.txt gate failed"

_assert_gate(TEXT)

# idempotent: a second run overwrites entry.txt with the same 99 chars (verified by edge test)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
