# One-line error message for real life.
LINE = 'Error 404: Motivation not found; please restart Monday, clear your cache of excuses, and try again after coffee.'

def main():
    assert 1 <= len(LINE) <= 180
    assert len(LINE.split()) <= 25
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
