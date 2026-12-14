import os

ENTRY = (
    "Borrowed Star Day: at dusk, pick the first star, name it after "
    "someone you miss, and text them: 'Saw your star. Thinking of you.'"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
