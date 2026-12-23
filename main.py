"""Write one funny line in the voice of a guilty alarm clock.

The program uses only the Python standard library. It writes a single
English line, at most 160 characters, to /output/entry.txt. When that
folder is not available during a local run, it writes entry.txt beside
this file instead so the result can still be checked.
"""

from pathlib import Path


LINE = (
    "I hit snooze on myself at 7:00, dreamed I woke you at 7:01, "
    "and woke up at 9:40 still applauding my dream self."
)


def output_path() -> Path:
    """Return the grader output path, or a local fallback path."""
    folder = Path("/output")
    if folder.is_dir():
        return folder / "entry.txt"
    return Path(__file__).resolve().parent / "entry.txt"


def main() -> None:
    """Validate the line and write it with one trailing newline."""
    if not 1 <= len(LINE) <= 160:
        raise ValueError("The line must contain 1 to 160 characters.")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("The line must stay on one line.")
    if not LINE.strip():
        raise ValueError("The line must not be only white space.")

    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")

    written = path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise RuntimeError("The written entry does not match the line.")
    if len(written.strip()) > 160 or len(written.strip().splitlines()) != 1:
        raise RuntimeError("The written entry breaks the one line limit.")
    print(LINE)


if __name__ == "__main__":
    main()
