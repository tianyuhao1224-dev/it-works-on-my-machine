"""Print the one-line excuse for the make.fun bounty."""

EXCUSE = (
    "It works on my machine because production lacks my .env, "
    "my lucky cache, and the file I renamed final_FINAL2 at 2:47 a.m."
)


def main() -> None:
    # The bounty asks for a single line of at most 200 characters.
    assert "\n" not in EXCUSE and len(EXCUSE) <= 200
    print(EXCUSE)


if __name__ == "__main__":
    main()
