#!/usr/bin/env python3
"""One-sentence office joke for the make.fun Office Joke-Off."""

JOKE = "The office coffee machine is the only coworker who never says 'per my last email,' which is why it deserves the promotion more than I do."

import os


def main():
    # The bounty asks for exactly one sentence, under 200 characters.
    assert JOKE.count(".") == 1 and len(JOKE) < 200
    print(JOKE)
    # The judges compare entries via /output/entry.txt; locally the
    # harness points there with MAKEFUN_OUTPUT_DIR instead.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
