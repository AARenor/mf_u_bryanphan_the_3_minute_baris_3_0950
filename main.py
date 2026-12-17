import os
import sys
from pathlib import Path

TEXT = "120g coffee, coarse. 600g water. 18h fridge. Dilute 1:2. Rinse the paper filter first so it adds nothing."


def output_dir() -> Path:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        raw = os.environ["MAKEFUN_OUTPUT_DIR"]
    elif "OUTPUT_DIR" in os.environ:
        raw = os.environ["OUTPUT_DIR"]
    else:
        raw = "/output"
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
