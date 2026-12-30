#!/usr/bin/env python3
"""
Change the coin. How much of your money should you bet on each flip, when you know the odds?

    python3 change_the_coin.py             the film's coin: 60 % heads, a win pays 1 dollar for each dollar bet
    python3 change_the_coin.py 55          another chance of heads, in per cent
    python3 change_the_coin.py 50 2        a win pays 2 dollars for each dollar bet
    python3 change_the_coin.py 60 1 7      other random flips: 7 in place of 20261228

Python 3 is enough, no packages. This is a calculation about a coin game. It is not advice about money.
"""
import math, random, sys

START, FLIPS, PLAYERS, SEED = 25, 300, 1000, 20261228


def step(factor):
    """Multiplying becomes walking: the step on the ruler (the logarithm). Times zero: down without return."""
    return math.log(factor) if factor > 0 else -1e9


def growth(f, p, b):
    """The average step per flip if you always bet the share f: p times the step up, plus q times the step down."""
    return p * step(1 + b * f) + (1 - p) * step(1 - f)


def where_growth_is_gone(best, p, b):
    """Right of the top the growth falls through zero. Halve the stretch again and again to find the place."""
    low, high = best, 1.0
    for _ in range(100):
        middle = (low + high) / 2
        low, high = (middle, high) if growth(middle, p, b) > 0 else (low, middle)
    return low


def middle_number_of_heads(p):
    """Line all possible players up by their number of heads. How many heads has the one in the middle?"""
    heads, up_to_here = 0, (1 - p)**FLIPS
    while up_to_here < 0.5 * (1 - 1e-12):
        heads += 1
        up_to_here += math.comb(FLIPS, heads) * p**heads * (1 - p)**(FLIPS - heads)
    return heads


def play(bets, p, b, seed):
    """1,000 players, 300 random flips each, the same flips for every bet size. Every list comes back sorted."""
    rng, ends, heads = random.Random(seed), [[] for _ in bets], []
    for _ in range(PLAYERS):
        flips = [rng.random() < p for _ in range(FLIPS)]
        heads.append(sum(flips))
        for f, end in zip(bets, ends):
            up, down = step(1 + b * f), step(1 - f)
            end.append(sum(up if flip else down for flip in flips))   # 0 = back at the 25 dollars of the start
    return [sorted(end) for end in ends], sorted(heads)


def percent(share):
    return f"{100 * share:.3g} %"


def dollars(place):
    """From a place on the ruler back to money."""
    money = START * math.exp(min(place, 600))
    if money > 1e12:                                                  # too long to write out
        zeros, rest = divmod(math.log10(START) + place / math.log(10), 1)
        return f"${10**rest:.1f} x 10^{zeros:.0f}"
    return f"${money:,.0f}" if money >= 1000 or money == 0 else f"${money:.2f}" if money >= 0.01 else f"${money:.2g}"


def picture(p, b, best, gone, width=61, up=7, down=3):
    """The hill in characters: # is growth above the ground, x is growth below it."""
    right, top = min(1.0, 1.25 * gone), growth(best, p, b)
    heights = [growth(right * i / (width - 1), p, b) / top * up for i in range(width)]
    lines = ["".join("#" if h >= row - 0.5 else " " for h in heights) for row in range(up, 0, -1)]
    lines += ["-" * width + " growth 0"]
    lines += ["".join("x" if h <= 0.5 - row else " " for h in heights) for row in range(1, down + 1)]
    marks = "".join("^" if i in [round(f / right * (width - 1)) for f in (best, gone)] else " " for i in range(width))
    lines += [marks, f"bet 0 % at the left edge, the marks at {percent(best)} and {percent(gone)}"]
    return "\n".join("  " + line.rstrip() for line in lines)


def number(text, name, low, high, example):
    """Read one number from the command line, or stop with a helpful sentence."""
    try:
        value = float(text.strip().rstrip("%").replace(",", "."))
    except ValueError:
        sys.exit(f'I cannot read "{text}" as a number. {name}: for example {example}.')
    if not low < value < high:
        sys.exit(f"{name}: more than {low} and less than {high}, for example {example}. You wrote {text}.")
    return value


def main(words):
    if len(words) > 3 or "-h" in words or "--help" in words:
        sys.exit(__doc__.strip())
    chance, b, seed = words + ["60", "1", str(SEED)][len(words):]
    chance = number(chance, "The chance of heads in per cent", 0, 100, 55)
    if chance < 1:
        sys.exit(f"The chance is in per cent, so {words[0]} is less than 1 in 100. Did you mean {100 * chance:g}?")
    b, seed = number(b, "What a win pays for each dollar bet", 0, 1000, 2), int(number(seed, "The seed", -1, 1e15, 7))
    p, q = chance / 100, (100 - chance) / 100
    print(f"The coin: heads {chance:g} times in 100. A win pays {b:g} for each 1 you bet, a loss takes the bet.")
    best = (p * b - q) / b                                            # the line of the film
    if best < 1e-12:
        return print(f"best share: 0 % (no edge)\nOn average a dollar bet loses {100 * abs(p * b - q):.3g} cents.")
    gone, heads = where_growth_is_gone(best, p, b), middle_number_of_heads(p)
    print(f"best share: {percent(best)}     f = (p x b - q) / b = ({p:g} x {b:g} - {q:g}) / {b:g} = {best:.4g}")
    print(f"growth per flip there: {100 * math.expm1(growth(best, p, b)):+.3g} %")
    print(f"the growth is gone at: {percent(gone)}, which is {gone / best:.2f} times the best share\n")
    print(picture(p, b, best, gone))
    most = "twice the best" if 2 * best <= 1 else "everything"        # nobody can bet more than everything
    bets = {"half the best": best / 2, "the best": best, most: min(2 * best, 1)}
    ends, played = play(bets.values(), p, b, seed)
    print(f"\n${START} of the middle player after {FLIPS} flips, calculated and played by {PLAYERS:,} (seed {seed})")
    print(f"  {'bet on each flip':<24}{'calculated':>16}{'played':>16}   end below ${START}")
    for (name, f), end in zip(bets.items(), ends):
        calculated = heads * step(1 + b * f) + (FLIPS - heads) * step(1 - f)
        below, middle = sum(place < -1e-9 for place in end), end[PLAYERS // 2 - 1]
        print(f"  {name:<15}{percent(f):>9}{dollars(calculated):>16}{dollars(middle):>16}   {below:,} of {PLAYERS:,}")
    print(f"  {'heads of that player':<24}{heads:>16}{played[PLAYERS // 2 - 1]:>16}")
    if played[PLAYERS // 2 - 1] != heads:
        print(f"Luck, no error: at the best share one more head is {(1 + b * best) / (1 - best):.3g} times the money.")


if __name__ == "__main__":
    main(sys.argv[1:])
