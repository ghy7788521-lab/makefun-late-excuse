EXCUSE = (
    "Sorry I'm running late — my elevator stopped at every floor "
    "like it was on a farewell tour."
)


def main() -> None:
    # The grader reads the excuse from /output/entry.txt; printing it too
    # keeps `python3 main.py` useful on its own.
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(EXCUSE + "\n")
    except OSError:
        pass
    print(EXCUSE)


if __name__ == "__main__":
    main()
