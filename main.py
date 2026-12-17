"""Last Cookie Excuse - one-line entry (max 120 chars)."""
import os

ENTRY = (
    "Santa left a note saying 'test one,' and I have never disobeyed "
    "a man who knows where I live."
)
LIMIT = 120


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"{path}: {len(ENTRY)} chars")
    print(ENTRY)


# Entry point: write the excuse exactly as judged.
if __name__ == "__main__":
    main()
