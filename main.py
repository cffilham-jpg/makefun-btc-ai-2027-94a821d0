"""Write the fixed Bitcoin and AI forecast to the selected output directory."""

import os
import tempfile
from pathlib import Path


ENTRY = "I'd bet 65% that by Dec 2027 at least one major AI agent platform settles agent-to-agent payments in bitcoin, while BTC still ends 2027 below $100,000."


def write_entry(directory: Path) -> Path:
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"
    destination.write_bytes(ENTRY.encode("utf-8"))
    return destination


def main() -> None:
    if not ENTRY.strip() or len(ENTRY) > 200:
        raise ValueError("Entry must contain non-whitespace text and at most 200 characters")

    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        destination = write_entry(Path(configured))
    else:
        for candidate in (Path("/output"), Path("./out")):
            try:
                destination = write_entry(candidate)
                break
            except OSError:
                continue
        else:
            destination = write_entry(Path(tempfile.mkdtemp()))

    print(destination)


if __name__ == "__main__":
    main()
