import os

LINE = (
    "I didn't drop you, I fainted: 47 devices, a smart fridge "
    "live-streaming itself, and next door's microwave screaming on my "
    "channel. My little orange light just needed a lie-down."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
