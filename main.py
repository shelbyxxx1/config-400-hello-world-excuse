"""Write a deterministic excuse about an AI agent protecting its job."""

import os
from pathlib import Path


LINE = "I added a 400-line config to print hello world because the one-line version was offered my job."


def main():
    output_directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_directory.mkdir(parents=True, exist_ok=True)
    output_path = output_directory / "entry.txt"
    output_path.write_text(LINE + "\n", encoding="utf-8")
    written_content = output_path.read_text(encoding="utf-8")
    assert written_content == LINE + "\n" and 1 <= len(written_content[:-1]) <= 300


if __name__ == "__main__":
    main()
