"""Write the one-line newspaper headline for crypto's last day.

The headline is a single line of at most 280 characters. main() prints it
to stdout and writes the exact same text to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

HEADLINE = "CRYPTO, 17, DIES PEACEFULLY IN ITS SLEEP: Bitcoin, Ethereum and 14,000 Altcoins Survived by Millions of Bagholders Who Insist It Is 'Just a Dip'"

assert len(HEADLINE) <= 280, "headline exceeds the 280-character limit"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HEADLINE + "\n")
    print(HEADLINE)

if __name__ == "__main__":
    main()
