"""One-line entry: Cat's Out-of-Office (make.fun)."""

import os

LINE = "Out of office: my human is on vacation, the food bowl is on autopilot, and I have promoted myself to management. Urgent matters may be left by the sunny window."


def main():
    print(LINE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
