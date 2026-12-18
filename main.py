import os

LINE = (
    "I ate it to spare everyone the polite 'no, you take it' "
    "dance that would have lasted until New Year."
)


def main():
    assert len(LINE) <= 120, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
