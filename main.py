import os

LINE = (
    "On my last day, 23 coworkers watched me make the office coffee. "
    "I teared up. Pam said, 'Wait, how many scoops?'"
)


def main():
    line = " ".join(LINE.split())
    assert 1 <= len(line) <= 140, len(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
