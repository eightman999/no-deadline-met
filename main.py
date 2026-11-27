import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "The deadline moved itself: it saw my to-do list, filed for witness protection, and now answers only to 'soon'.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
