"""Write the cat's out-of-office auto-reply to the entry file.

The joke is the whole program: one fixed line, written exactly the
same way on every run, with no network and no randomness involved.
"""

from pathlib import Path

# The auto-reply itself. It has to read like a cat set it up: the
# human is away, the cat has taken over, and your message is not
# surviving contact with the desk.
AUTO_REPLY = (
    "Out of office: my human is on vacation, so I have promoted "
    "myself to management. Your email will be reviewed after my "
    "nap, knocked off the desk, and ignored with confidence."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Create the output directory if needed and write the line."""
    # The gate accepts 1 to 200 characters; fail loudly in testing
    # rather than quietly shipping a line that gets zeroed.
    assert 1 <= len(AUTO_REPLY) <= 200, len(AUTO_REPLY)
    assert AUTO_REPLY.strip() == AUTO_REPLY
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(AUTO_REPLY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
