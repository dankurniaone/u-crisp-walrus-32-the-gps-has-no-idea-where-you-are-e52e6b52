import os

LINE = "In 400 metres, turn left at the goat. The goat is not on my map. Neither are you."

MAX_CHARS = 200


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise SystemExit("line must be 1-200 characters, got %d" % len(LINE))
    if "\n" in LINE:
        raise SystemExit("entry must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), os.path.join(out_dir, "entry.txt")))


if __name__ == "__main__":
    main()
