"""One-sentence excuse from an umbrella that failed in the rain."""

import os

# The crosswind, station, and nine o'clock details pin the blame on a specific rushed moment.
ENTRY = (
    "In my defense, you tilted me into that crosswind outside the station "
    "before your nine o'clock, and I have eight thin ribs and one rusty "
    "hinge, not a contract that covers heroics."
)


def main():
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
