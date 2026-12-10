#!/usr/bin/env python3
"""One-sentence office joke for the make.fun Office Joke-Off."""

JOKE = "The office coffee machine is the only coworker who never says 'per my last email,' which is why it deserves the promotion more than I do."

def main():
    # The bounty asks for exactly one sentence, under 200 characters.
    assert JOKE.count(".") == 1 and len(JOKE) < 200
    print(JOKE)

if __name__ == "__main__":
    main()
