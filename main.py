import os

# One-line cron confession entry.
ENTRY = "Good news: it ran monthly. Bad news: I interpreted that as 43,200 times this month."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
