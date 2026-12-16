import os

TEXT = (
    "1. Scoop out 2 cups of soup into a mug; set aside.\n"
    "2. Add 2 cups water and 1 cup low-salt stock (or water) to the pot; stir.\n"
    "3. Add 2 peeled, halved potatoes and 1 cup frozen peas; simmer 10 minutes, then remove potatoes.\n"
    "4. Stir in 1/2 cup cooked rice plus juice of 1/2 lemon; simmer 2 more minutes.\n"
    "5. Taste, then fold back the 2 scooped cups only if needed.\n"
    "6. Serve.\n"
    "Why it works: extra unsalted liquid dilutes salt through the whole pot, and starch and acid make the same salt taste milder."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
