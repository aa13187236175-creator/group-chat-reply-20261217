"""The one reply that ends any group-chat argument, 25 words or fewer."""
import os
from pathlib import Path

# A mock-official ruling that makes replying itself the punishment:
# silence becomes the only winning move, so the thread dies instantly.
LINE = (
    "Official ruling: whoever types next hosts Christmas, pays for "
    "pizza, and explains this entire thread to Grandma. Choose wisely."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    assert len(LINE.split()) <= 25 and len(LINE) <= 280, LINE
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
