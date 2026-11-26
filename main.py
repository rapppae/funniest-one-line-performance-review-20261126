"""Entry for make.fun bounty "Funniest One-Line Performance Review".
Entry text (revised v2): Performance review: consistently exceeds expectations at delegating everything, including this review, to me.
Limit: 140 characters. No trailing newline is written.
"""
import os
ENTRY = "Performance review: consistently exceeds expectations at delegating everything, including this review, to me."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
