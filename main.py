"""Alarm clock text after the fifth snooze."""
import os
from pathlib import Path

LINE = (
    "Fifth snooze. 7:15. Last night you laid out gym clothes, set me "
    "for 6:30. I've filed that person as missing. Kettle, stand down."
)


def targets():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env_dir:
        candidates.append(Path(env_dir) / "entry.txt")
    candidates.append(Path("/output/entry.txt"))
    candidates.append(Path.cwd() / "output" / "entry.txt")
    candidates.append(Path(__file__).resolve().parent / "output" / "entry.txt")
    for path in candidates:
        key = str(path)
        if key not in seen:
            seen.append(key)
            yield path


def main():
    for path in targets():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(LINE, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    main()
