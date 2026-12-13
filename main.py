"""Your Fridge Light Saw Everything at 3 A.M. - one-line entry."""

import os

LINE = (
    "I lit her at 3 a.m. eating half her kid's birthday cake over the sink: "
    "'just fixing the frosting.' She'll blame Dad at breakfast; "
    "it now spells half a name."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
