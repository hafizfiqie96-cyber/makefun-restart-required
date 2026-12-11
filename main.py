"""Writes the one-line 'Restart Required to Install Updates' popup to /output/entry.txt."""
import os

LINE = (
    "Restart required: we waited until you had 40 unsaved tabs and final_v7_REAL.docx open, then picked now. "
    "[Restart now] [Ask again in 10 min, mid-sentence]"
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
