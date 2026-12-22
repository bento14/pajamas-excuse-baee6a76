import os

DRAFT = (
    "I negotiated one little snooze with my alarm clock this morning, "
    "and somehow my pajamas ended up winning custody of the entire day."
)

ENTRY = (
    "I negotiated one snooze with my alarm, and somehow my pajamas "
    "ended up with custody of the entire day."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
