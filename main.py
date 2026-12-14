"""Write the phone battery's one-line verdict to /output/entry.txt."""

import os

LINE = (
    "I'm at 3% because you used me as a flashlight to find my charger, "
    "then abandoned us both between the couch cushions."
)


# The betrayal is specific: the battery spent its last charge helping
# find the very charger its owner then left it beside, unfound.
def _verdict_keeps_its_shape(line: str) -> bool:
    # A dying battery gets one breath, so the opener and the sofa
    # landing both have to survive any future edit untouched.
    return line.startswith("I'm at 3%") and line.endswith("cushions.")


def main() -> None:
    assert _verdict_keeps_its_shape(LINE)
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    assert len(LINE.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
