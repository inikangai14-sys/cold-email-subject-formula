import os
from pathlib import Path

TEXT = (
    "Formula: [Name], [specific trigger: launch, hire, expansion]: "
    "[peer company] [measured result with number]? "
    "Example: Maya, Acme warehouse #3: "
    "DepotCo cut late orders 31%?"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
