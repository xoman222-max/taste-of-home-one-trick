import os

# Taste of Home: one line, one trick.
LINE = "Mom's tomato egg noodles: fry the eggs first till lacy-gold, pull them out, then simmer tomatoes in the same pan till jammy—Dad still pretends he isn't hovering for the first steaming bowl."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
