import os

LINE = (
    "AI stocks beat Bitcoin over the next 12 months: they sell into "
    "payroll, the biggest budget on Earth, while Bitcoin sells into "
    "savings, the most defended."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
