import os

ENTRY = "Known issue: human sleep cycle ships at 24.2h; Earth runs 24h. Drift accumulates nightly. Workaround remains alarm clock plus resentment."


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, len(text)
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text, "entry must be a single line"
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        out = os.path.join(os.getcwd(), "entry.txt")
        with open(out, "w", encoding="utf-8") as f:
            f.write(text)
    print(out)
    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
