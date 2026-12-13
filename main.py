import os

LINE = (
    "Mom's fried chicken: soak it overnight in buttermilk with a spoon of "
    "hot sauce, then fry in cast iron till the golden crust crackles. "
    "Dad 'tests' a drumstick before anyone sits down."
)


def main():
    # Gate: UTF-8 text, 1-200 characters, not only white space.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip(), "entry must not be only white space"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
