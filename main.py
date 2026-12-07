import os

ENTRY_PARTS = [
    "Velcro, because as a kitten he climbed ",
    "my trouser leg and stayed attached ",
    "through two rooms, a staircase, ",
    "and making tea.",
]


def entry_text():
    return "".join(ENTRY_PARTS)


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_text())


def main():
    write_entry()
    print(entry_text())


if __name__ == "__main__":
    main()
