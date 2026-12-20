import os

LINE = (
    "I remembered during your party, panicked, and ordered a cake to my own "
    "house — three days later I'm twelve slices deep, wearing a paper hat, "
    "and technically the only guest."
)


def main():
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
