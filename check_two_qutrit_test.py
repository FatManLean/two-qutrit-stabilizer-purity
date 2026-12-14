"""Exact finite checks for Two-Qutrit-Follow-Up.pdf. Run with Python 3.9+.

Uses the standard library only. No certificate data or numerical tolerances.
This verifies the constructions; it does not prove the global v4 inequality.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

POINTS = tuple(product(range(3), repeat=2))
LABELS = tuple(product(POINTS, repeat=2))
ORIGIN = (0, 0)


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def dot(x, y):
    return x[0]*y[0] + x[1]*y[1]


def add(x, y):
    return ((x[0]+y[0]) % 3, (x[1]+y[1]) % 3)


def h(x):
    i, j = x
    return (i**3 - 3*i*j*j) % 9


def shear(a, b, x):
    i, j = x
    return ((a*i+b*j) % 3, (b*i-a*j) % 3)


def roots(exponents):
    """A list c represents the number sum_j c[j] * exp(2 pi i j/9)."""
    c = [0]*9
    for k in exponents:
        c[k % 9] += 1
    return c


def squared_modulus(c, denominator):
    # Multiply by the conjugate. Reduce zeta^6 = -1 - zeta^3.
    r = [0]*9
    for i, j in product(range(9), repeat=2):
        r[(i-j) % 9] += c[i]*c[j]
    for k in (8, 7, 6):
        r[k-6] -= r[k]
        r[k-3] -= r[k]
    require(r[1:6] == [0]*5, 'Expected a rational squared modulus')
    return Q(r[0], denominator**2)


def overlaps(state, denominator):
    """Amplitudes are state[x] / denominator. Return t for the 80 nonidentity errors."""
    row = []
    for u, v in LABELS:
        total = [0]*9
        for x in POINTS:
            y = add(x, u)
            phase = 3*dot(v, x)
            for i, r in enumerate(state[x]):
                if r:
                    for j, s in enumerate(state[y]):
                        total[(i-j+phase) % 9] += r*s
        row.append(squared_modulus(total, denominator**2))
    require(row[0] == 1 and sum(row) == 9, 'Norm or Parseval check failed')
    return row[1:]


def summary(r):
    return sum(t*t for t in r)/80, max(t*t for t in r)


def main():
    # First state is phi. The other nine are D_(a,b) F phi.
    first = {x: roots([h(x)]) for x in POINTS}
    rows = [overlaps(first, 3)]
    expected = [{(ORIGIN, v) for v in POINTS[1:]}]
    for a, b in POINTS:
        state = {y: roots(h(x)+3*dot(x, y)+6*dot(y, shear(a, b, y))
                          for x in POINTS) for y in POINTS}
        rows.append(overlaps(state, 9))
        expected.append({(u, shear(a, b, u)) for u in POINTS[1:]})

    for row, pred in zip(rows, expected):
        require(Counter(row) == {Q(0): 8, Q(1, 9): 72}, 'Unexpected spectrum')
        require({e for e, t in zip(LABELS[1:], row) if not t} == pred,
                'Unexpected zero set')
        require((1 + sum(t*t for t in row))/9 == Q(17, 81), 'Purity')
        require(summary(row) == (Q(1, 90), Q(1, 81)), 'Fixed entangled input')
    print('PASS   10 states x 80 errors, eight zeros per state, purity 17/81')
    for col in zip(*rows):
        require(col.count(0) == 1, 'Missing or repeated zero')
        require(sum(t*t for t in col)/10 == Q(1, 90), 'Unequal miss rates')
    print('PASS   each error has one zero and nine identical nonzero overlaps')
    print('PASS   fixed state worst miss 1/81, private draw 1/90 for every error')

    c = (0, 1, -1)
    pair = {x: [c[x[0]]*c[x[1]]] + [0]*8 for x in POINTS}
    r = overlaps(pair, 2)
    require(summary(r) == (Q(1, 64), Q(1, 16)), 'Product input')
    print('PASS   example product input has mean miss 1/64 and worst miss 1/16')

    basis = overlaps({x: [int(x == ORIGIN)] + [0]*8 for x in POINTS}, 1)
    flat = overlaps({x: [1] + [0]*8 for x in POINTS}, 3)
    require(all(a*b == 0 for a, b in zip(basis, flat)), 'Distinct inputs')
    print('PASS   two different inputs catch all 80 errors in the model')


if __name__ == '__main__':
    main()
