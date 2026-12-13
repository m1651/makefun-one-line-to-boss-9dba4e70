import os

LINE = (
    "You renamed my deck final_v7_REAL, presented slide 9 as your "
    "breakthrough, then asked why I never show ownership — "
    "I do, boss, it just keeps coming back with your name on it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
