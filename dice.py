"""Exact probabilities for independent, fair dice."""
from fractions import Fraction
from random import randint

SIDES = (4, 6, 8, 10, 12, 20, 100)

def validate(count, sides, modifier=0):
    if type(count) is not int or not 1 <= count <= 100:
        raise ValueError('Dice count must be an integer from 1 to 100.')
    if type(sides) is not int or sides not in SIDES:
        raise ValueError('Unsupported die size.')
    if type(modifier) is not int:
        raise ValueError('Modifier must be an integer.')

def distribution(count, sides, modifier=0):
    """Return outcome counts, using exact integer sliding-window convolution."""
    validate(count, sides, modifier)
    counts = [1]
    for _ in range(count):
        next_counts = []
        window = 0
        for i in range(len(counts) + sides - 1):
            if i < len(counts):
                window += counts[i]
            if i >= sides:
                window -= counts[i-sides]
            next_counts.append(window)
        counts = next_counts
    return {i+count+modifier: n for i,n in enumerate(counts)}

def expected_value(count, sides, modifier=0):
    validate(count, sides, modifier)
    return Fraction(count*(sides+1), 2)+modifier

def roll(count, sides, modifier=0):
    validate(count, sides, modifier)
    return sum(randint(1,sides) for _ in range(count))+modifier


def parse_notation(notation):
    """Parse NdS[+/-M], allowing omitted count, case and spacing."""
    import re
    if not isinstance(notation, str) or len(notation) > 100:
        raise ValueError('Expected dice notation, e.g. 2d6+3.')
    match = re.fullmatch(r'\s*([0-9]*)\s*[dD]\s*([0-9]+)(?:\s*([+-])\s*([0-9]+))?\s*', notation)
    if not match:
        raise ValueError('Expected dice notation, e.g. 2d6+3.')
    count, sides, sign, amount = match.groups()
    result = (int(count or '1'), int(sides), int((sign or '+') + (amount or '0')))
    validate(*result)
    return result


def target_probability(count, sides, target, modifier=0, comparison='>='):
    """Return an exact Fraction for a comparison against the target."""
    import operator
    comparisons = {'>=': operator.ge, '>': operator.gt, '<=': operator.le,
                   '<': operator.lt, '==': operator.eq, '!=': operator.ne}
    if type(target) is not int:
        raise ValueError('Target must be an integer.')
    if not isinstance(comparison, str) or comparison not in comparisons:
        raise ValueError('Unsupported comparison.')
    outcomes = distribution(count, sides, modifier)
    compare = comparisons[comparison]
    return Fraction(sum(n for value, n in outcomes.items() if compare(value, target)), sides**count)
