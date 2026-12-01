import os

# Final line: picked from 24 scored candidates in the prep notes.
# A phone that has ended 4,000 arguments by dying at the perfect moment
# announces that this time, sadly, it means it.
ENTRY = "I have ended 4,000 arguments by dying at the perfect moment. This time, sadly, I mean it."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
