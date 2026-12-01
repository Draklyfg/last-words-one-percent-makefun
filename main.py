"""Write one line of last words from a phone at 1% battery."""

import os


ENTRY = "Battery health 78%, 4,102 cycles, 1% left \u2014 I survived three years of 3 a.m. doomscrolls only to die filming his breakfast."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
