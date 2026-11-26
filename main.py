"""Entry for make.fun bounty "Funniest One-Line Performance Review".
Entry text (revised v2): Review: excels at assigning me impossible tasks at 5pm Friday, then rating my response time on Monday. Promoted to management.
Limit: 140 characters. No trailing newline is written.
"""
import os
ENTRY = "Review: excels at assigning me impossible tasks at 5pm Friday, then rating my response time on Monday. Promoted to management."
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
if __name__ == "__main__":
    main()
