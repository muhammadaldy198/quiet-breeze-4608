import os

TEXT = (
    "3 PM desk fan waved the sticky note on your empty mug at 2:47; "
    "you stuck it there at 11:40 instead of pouring. Refill, surrender."
)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 160
    assert "\n" not in text
    assert "3 PM" in text and "empty mug" in text and "Refill" in text
    assert "desk fan" in text and "2:47" in text and "11:40" in text
    assert text.endswith("surrender.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
