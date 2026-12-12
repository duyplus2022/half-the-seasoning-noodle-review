"""Half the Seasoning, All the Denial.

A one-line Yelp review, written by the instant noodle pack itself:
the fourth pack since Monday, steeped at 2:38am beside blank 9am
slides, served with only half its seasoning packet and thoroughly
unimpressed by the gesture.

Running this script writes the review to entry.txt in the output
directory (MAKEFUN_OUTPUT_DIR, defaulting to /output). The file is
UTF-8, exactly one line, with no trailing newline.
"""

import os

ENTRY = (
    "I'm his fourth pack since Monday, steeped at 2:38am in a "
    "coffee-ringed mug beside his blank 9am slides. 1/5 stars for "
    "holding back half my seasoning like my sodium is what's "
    "ruining his life."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
