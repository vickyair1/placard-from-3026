import os

LINE = "Smoke alarm, 2026: a ceiling disc that sounded for toast and shower steam, and when its battery faded chirped every forty seconds through the night until someone stood on a chair and silenced it with a broom handle."

def main():
    # Gate: 1-280 UTF-8 characters, one sentence.
    assert 1 <= len(LINE) <= 280
    assert LINE.count(".") == 1 and LINE.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE, end="")

if __name__ == "__main__":
    main()
