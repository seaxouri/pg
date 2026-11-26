#!/usr/bin/python3

import itertools

ALL_SYMBOLS = ["a", "b", "c", "f", "e", "m", "p", "q", "s", "t", "w", "x"]

def score_guess(secret, guess):
    exact = sum(s == g for s, g in zip(secret, guess))

    secret_remaining = []
    guess_remaining = []
    for s, g in zip(secret, guess):
        if s != g:
            secret_remaining.append(s)
            guess_remaining.append(g)

    misplaced = 0
    for g in guess_remaining:
        if g in secret_remaining:
            misplaced += 1
            secret_remaining.remove(g)

    return exact, misplaced


def main():
    print("Full symbol set:")
    print("a b c f e m p q s t w x")
    print("\nEnter 6 symbols to use (space-separated).")
    print("Use '?' for one wildcard symbol that can match ANY of the 12 symbols.")

    raw_symbols = input("> ").split()
    if len(raw_symbols) != 6:
        print("You must enter exactly 6 symbols.")
        return

    expanded_symbols = []
    for s in raw_symbols:
        if s == "?":
            expanded_symbols.extend(ALL_SYMBOLS)
        else:
            if s not in ALL_SYMBOLS:
                print(f"Invalid symbol: {s}")
                return
            expanded_symbols.append(s)

    symbols = sorted(set(expanded_symbols))

    print(f"\nEffective symbol set: {symbols}")
    print(f"Total symbols available: {len(symbols)}")

    candidates = [''.join(p) for p in itertools.product(symbols, repeat=4)]
    print(f"{len(candidates)} possible patterns initialized.")

    while True:
        print("\nEnter your guess (4 symbols, no spaces):")
        guess = input("> ").strip()
        if len(guess) != 4:
            print("Guess must be exactly 4 symbols.")
            continue

        print("Enter exact and misplaced counts on one line (e.g., '1 2'):")
        try:
            exact, misplaced = map(int, input("> ").split())
        except:
            print("Invalid input. Enter two integers like: 1 2")
            continue

        new_candidates = []
        for c in candidates:
            e, m = score_guess(c, guess)
            if e == exact and m == misplaced:
                new_candidates.append(c)

        candidates = new_candidates
        print(f"Remaining possible patterns: {len(candidates)}")

        if len(candidates) <= 20:
            print("Candidates:", candidates)

        if len(candidates) == 1:
            print("Solution found:", candidates[0])
            break

        if len(candidates) == 0:
            print("No possible solutions remain — inconsistent clues.")
            break


if __name__ == "__main__":
    main()
