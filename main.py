"""Write the elevator's one-line excuse for the make.fun competition."""

from pathlib import Path


ENTRY_PATH = Path("/output/entry.txt")


def elevator_excuse() -> str:
    """Return the elevator's explanation for stopping between floors."""
    return (
        "I stopped between 7 and 8 because the man from 7 presses every "
        "button, then sighs at me like I invented gravity."
    )


def encode_entry(line: str) -> bytes:
    """Encode one line as UTF-8 with a single LF on every platform."""
    if "\n" in line or "\r" in line:
        raise ValueError("The excuse must fit on one line.")
    return line.encode("utf-8") + b"\n"


def write_entry(destination: Path, content: bytes) -> None:
    """Create the parent directory and replace the entry's contents."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(content)


def main() -> None:
    """Save the excuse in the competition's output directory."""
    content = encode_entry(elevator_excuse())
    write_entry(ENTRY_PATH, content)


if __name__ == "__main__":
    main()
