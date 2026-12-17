"""Entry for make.fun bounty u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68."""
import os

ENTRY = "I drop out during the final scene because you spent the whole film explaining it to me."


def main():
    assert 1 <= len(ENTRY.encode("utf-8")) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
