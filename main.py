"""The Printer Filed for Emotional Leave — make.fun entry for u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.

Writes one original line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
"""
import os

LINE = 'The printer sensed my deadline, filed for emotional leave, and is now holding my boarding pass hostage until IT negotiates its return.'

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert "\n" not in LINE, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written: a truncated or empty entry must fail loudly.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE, "entry.txt does not match the entry"

if __name__ == "__main__":
    main()
