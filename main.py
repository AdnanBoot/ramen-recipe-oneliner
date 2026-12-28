import os

LINE = "Simmer pork bones with charred onion 6 hours, boil wheat noodles 90 seconds, season with shoyu tare, top with chashu, ajitama and scallions, then swirl black garlic oil in a figure eight."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 200, f"length {len(text)} out of gate"
    assert "\n" not in text, "must be a single line"
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
