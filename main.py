"""Adobo: Two Untouched Minutes — a one-line home recipe for make.fun."""

import os

# The trick is patience: vinegar first, alone and untouched, so the sharp
# edge cooks off before anything else joins the pan.
ENTRY = (
    "Mom's chicken adobo: boil the vinegar alone in the hot pan, untouched, "
    "for two minutes — that peppery steam smells like Sunday, and the sauce "
    "turns glossy, never sour."
)


def main():
    output_path = os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
