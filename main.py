import os

LINE = (
    "I didn't vanish in the rain, I quit mid-shift: three broken ribs, "
    "one taxi door, and you still expected me to bloom like a loyal parachute."
)


def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
