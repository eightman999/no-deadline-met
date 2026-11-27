import os
from pathlib import Path


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(
        "I did not miss the deadline; I generously gave it a head start and it has been hiding ever since.\n",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
