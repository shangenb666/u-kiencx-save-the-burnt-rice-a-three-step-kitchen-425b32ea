"""Save the Burnt Rice: A Three-Step Kitchen Rescue entry.

Exactly three steps: lift pale rice, bread absorbs smoke, taste-check.
"""

ENTRY = "1. Off heat now; don't stir—spoon only pale top rice into a clean bowl, leaving every black grain behind. 2. Lay 1 slice white bread on top, lid on 10 minutes to pull smoke. 3. Fluff with 1 tsp butter; if 3 grains still taste burnt, repeat bread 5 minutes."


def main() -> None:
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
