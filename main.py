"""Wi-Fi Password Punchline Sprint — make.fun entry.

Writes a single one-line joke about Wi-Fi passwords
(1-140 characters) to /output/entry.txt.
"""

import os

JOKE = (
    "The Wi-Fi password is 'incorrect' \u2014 everyone types it wrong, "
    "and the router keeps agreeing with them."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 140, "entry must be 1-140 characters"
    assert JOKE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
