import os

LINE = (
    "Update: the one-line fix is in. It is line 4,812 of the new codebase. "
    "Day three, still calling it a patch in the commit message."
)


def main():
    # One status line, posted cheerfully on day three of the "quick" fix.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
