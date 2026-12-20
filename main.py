import os
from pathlib import Path

LINE = (
    "7:15, fifth snooze: I've cancelled the shower, breakfast's a banana "
    "at a red light, and yesterday's shirt is on sniff-test probation."
)


def output_folders():
    folders = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        folders.append(Path(env_dir))
    folders.extend([Path("/output"), Path("./output")])
    # Keep order, drop repeats if the env var points at a fallback.
    return list(dict.fromkeys(folders))


def write_entry():
    for folder in output_folders():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            (folder / "entry.txt").write_text(LINE, encoding="utf-8")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
