"""Cat's Out-of-Office one-liner entry for make.fun."""

import os

ENTRY = "Out of office until Monday: I have knocked your mug off the counter and will be unavailable for questions."


def main() -> None:
    print(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
