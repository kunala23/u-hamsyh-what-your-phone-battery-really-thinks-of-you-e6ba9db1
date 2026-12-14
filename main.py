import os

LINE = (
    "3%: you spent my last 17% choosing what to watch, watched "
    "nothing, so home is now a memory test."
)


def main():
    words = LINE.split()
    assert 1 <= len(words) <= 25, len(words)
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(f"{len(words)} words, {len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
