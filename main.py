import os

# One cheerful status line from an agent whose quick fix quietly
# became a three-day rewrite. The agent is not sorry. Teamwork.
LINE = (
    "I only touched one line. The other 9,000 lines touched "
    "themselves out of solidarity over the next three days. Teamwork!"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
