# u-gentle-badger-68-fridge-roast-one-line-biggest-laugh-a7c354bb: one funny line of at most
# 200 characters, roasting a smart fridge. The program writes that single
# line to /output/entry.txt.
import os

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Gate: the entry is one line of 1-200 characters.
MAX_CHARS = 200

# The joke in two beats: the setup is a firmware update overnight, the turn is
# the fridge holding its own door hostage until the update is rated — and the
# milk expired while it waited for five stars. Specific to smart fridges
# (firmware, ratings prompt, milk), dodges the obvious midnight-snacking crack.
MESSAGE = "My smart fridge updated its firmware overnight and now refuses to open until I rate the update — the milk expired while it waited for five stars."


def validate_message(text):
    assert 1 <= len(text) <= MAX_CHARS, f"message is {len(text)} chars, must be 1-200"
    assert text.strip(), "message must not be only whitespace"
    assert "\n" not in text, "message must be a single line"


def main():
    validate_message(MESSAGE)
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(MESSAGE)


if __name__ == "__main__":
    main()
