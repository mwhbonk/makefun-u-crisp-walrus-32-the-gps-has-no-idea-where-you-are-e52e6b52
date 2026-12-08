"""Entry for make.fun's "The GPS Has No Idea Where You Are" bounty.

Writes exactly one line of dialogue, spoken by a GPS unit to a driver who is
completely lost, to <output dir>/entry.txt as UTF-8.

The program is deterministic: no clock, no randomness, no network, no input.
Two runs always write the same bytes.
"""

import os

# One spoken line, in the calm and helpful register of a navigation unit.
# The joke: the device opens with chirpy praise and a confident instruction,
# then lets slip that the instruction only exists to buy itself time, because
# it is exactly as lost as the driver. The praise up front makes the cheerful
# confidence audible before the admission lands.
LINE = (
    "You're doing great! Please continue straight for two miles. "
    "That should give me enough time to find this road on my map."
)

# The contest gate: 1 to 200 characters, a single line, not only white space.
MAX_CHARS = 200


def check(line: str) -> str:
    """Refuse to write anything the gate would reject."""
    if "\n" in line or "\r" in line:
        raise ValueError("the entry must be a single line")
    if not line.strip():
        raise ValueError("the entry must not be empty")
    if len(line) > MAX_CHARS:
        raise ValueError(f"the entry is {len(line)} characters, over {MAX_CHARS}")
    return line


def main() -> None:
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(check(LINE))


if __name__ == "__main__":
    main()
