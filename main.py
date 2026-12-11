"""One-line Yelp review, written by the dog who lives here.

Rating first, then the complaint, then the 3 a.m. reason he keeps
coming back: a shared banana on the kitchen floor.
"""

import os

LINE = (
    "4 stars. He locks the bathroom door like I haven't seen worse. "
    "At 3 a.m. he sits on the kitchen floor, splits one banana, tells me everything. "
    "Ambience: haunted. Staff: mine."
)


def main():
    assert len(LINE) <= 199, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
