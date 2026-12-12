# One-line error message for real life (optimized: decision fatigue, 503).
LINE = 'Error 503: Decision service unavailable — 47 tabs open, no snacks detected; please close something, eat, and retry choosing dinner.'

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
