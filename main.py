"""The Printer Filed for Emotional Leave — make.fun entry for u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'The printer sensed my deadline, filed for emotional leave, and is now holding my boarding pass hostage until IT negotiates its return.'

def write_entry(path, text):
    """Write the entry and read it back; a partial write must fail loudly."""
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the entry"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    write_entry(os.path.join(out_dir, "entry.txt"), LINE)

if __name__ == "__main__":
    main()
