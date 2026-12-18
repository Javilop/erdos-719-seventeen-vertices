"""Integer checker for the rank-three, seventeen-point certificates.

The proof is in paper.pdf. This file constructs the local score tables
directly from the incidence identities. No LP software or LP output
other than the listed integer multipliers is used.
"""
from functools import lru_cache
from itertools import combinations as choose, combinations_with_replacement as multi, permutations
from math import comb, prod
from pathlib import Path
import json

SCALE = 910_000_000
CASES = (*range(12, 18), 'dense')
ROOT = Path(__file__).resolve().parents[1]
FIVE = tuple(range(5))
TRIPLES = tuple(map(frozenset, choose(FIVE, 3)))
PAIRS = tuple(map(frozenset, choose(FIVE, 2)))


def need(test, message):
    if not test:
        raise ValueError(message)


def masks(a, j, w, dense):
    """G_j. Exhaust labelled five-sets. One bits denote holes."""
    marked = set(range(j))
    for mask in range(1 << 10):
        holes = {t for i, t in enumerate(TRIPLES) if mask >> i & 1}
        counts = [sum(x not in t for t in holes) for x in FIVE]
        if any(not counts[x] and marked - {x} for x in FIVE):
            continue
        score = len(holes) * (SCALE // 455 * 7 if dense else SCALE // 91)
        for x in FIVE:
            c = int(x in marked)
            r = j - c
            score += w('cons', r, counts[x]) * (-(a-4+r) if c else 17-a-r)
            link = [t - {x} for t in holes if x in t]
            for t in link:
                score += w('degree', c, len(t & marked))
            for t, u in choose(link, 2):
                i, l = sorted((len(t & marked), len(u & marked)))
                score += (1 if t & u else 13) * w('stars', c, i, l)
        for p in PAIRS:
            bad = [next(iter(t - p)) for t in holes if p <= t]
            y = len(marked.intersection(bad))
            r = len(p & marked)
            score += w('pair', r, j-r, len(bad)-y, y)
        for t in TRIPLES:
            # At x outside t, only the three triples using x and a pair of t.
            i, l = sorted(sum((t - {v}) | {x} in holes for v in t)
                          for x in set(FIVE) - t)
            score += w('extend', int(t in holes), i, l)
        yield score


def vertices(a, c, w, dense):
    """V_c. Count incident holes by the other two colours."""
    u, v = a-1+c, 17-a-c
    cap = 120 if dense else (31 if c == 0 else 53)
    for i in range(min(comb(u, 2), cap) + 1):
        for j in range(min(u*v, cap-i) + 1):
            for k in range(min(comb(v, 2), cap-i-j) + 1):
                d = (i, j, k)
                score = 0
                for l in range(3):
                    score -= 91 * w('degree', c, l) * d[l]
                    for r in range(l, 3):
                        number = comb(d[l], 2) if r == l else d[l]*d[r]
                        score -= 13 * w('stars', c, l, r) * number
                yield score


def pairs(a, r, w, dense):
    """P_r. There are u unmarked and v marked outside points."""
    u, v = a-2+r, 17-a-r
    choices = [(l, i, j) for l in range(4) for i in range(4-l)
               for j in range(l+1)]
    for x in range(u+1):
        for y in range(v+1):
            t = x+y
            score = -(15-t) * w('pairG', t) - t * w('pairX', t)
            score -= (124+44*r+13*t) * w('cap', t)
            for l, i, j in choices:
                n = (comb(x, i) * comb(u-x, 3-l-i) *
                     comb(y, j) * comb(v-y, l-j))
                score -= w('pair', r, l, i, j) * n
            yield score


def triples(a, w, spread, dense):
    """T. Three pair values, with the face degree if present."""
    for t in multi(range(1, 16), 3):
        s = sum(t)
        yield sum(w('pairX', i) + s*w('cap', i) for i in t) + w('star3', 1, -1, s-3)
    for t in multi(range(15), 3):
        s = sum(t)
        score = sum(w('pairG', i) + s*w('cap', i) for i in t)
        for c in range(max(0, 14-s), min(14-max(t), a-3)+1):
            if c == 1 and not dense:
                continue
            loss = c * sum(k * sum(i <= j for i in t) for j, k in spread[c])
            yield score + w('star3', 0, c, s) - c*w('C', c) - loss


def profiles(a, w, dense):
    """Y. Each of the fourteen outside points blocks 0, 1, 2 or 3 pairs."""
    for j in (0, 1):
        for x in range(15):
            if not j and ((x == 1 and not dense) or x > a-3):
                continue
            for y in range(15-x):
                for z in range(15-x-y):
                    counts = (x, y, z, 14-x-y-z)
                    total = sum(i*v for i, v in enumerate(counts))
                    score = -w('star3', j, -1 if j else x, total)
                    for length, rule in [(2, 'extend'), (3, 'n3')]:
                        if length == 3 and a < 17:
                            continue
                        for seq in multi(range(4), length):
                            ways = prod(comb(n, seq.count(i)) for i, n in enumerate(counts))
                            score -= ways * w(rule, j, *seq)
                    yield score


def block_weight(a, profile):
    """Return floor(3 times SCALE times the sampling weight)."""
    n = 17 if a == 17 else 16
    num = prod(max(0, n-3-c-j) for j, c in enumerate(sorted(profile, reverse=True)))
    den = prod(n-4-i for i in range(4))
    far = sum(profile)-4 if a == 17 else 0
    return (3*SCALE*13*den) // ((169+far)*den - 156*num)


def blocks(a, w, spread, dense):
    """B. Charge each ordered pair of faces by its shared pair."""
    for profile in multi(range(1 if dense else 2, a-2), 4):
        score = block_weight(a, profile)
        for c in profile:
            score += w('C', c)
            for j, k in spread[c]:
                # j < 14-c, so c itself never passes this test.
                score += k * sum(d >= 14-j for d in profile)
        yield score



def prefix_representatives():
    """Cover all five-point restrictions by explicit relabellings."""
    seen, reps = set(), []
    for mask in range(1 << 10):
        if mask in seen:
            continue
        reps.append(mask)
        holes = [t for i, t in enumerate(TRIPLES) if mask >> i & 1]
        for perm in permutations(FIVE):
            image = [frozenset(perm[v] for v in t) for t in holes]
            seen.add(sum(1 << TRIPLES.index(t) for t in image))
    need(seen == set(range(1 << 10)), 'five-point orbit coverage')
    need(len(reps) == 34, 'five-point orbits')
    return reps


def sixes(w):
    """U. Relabel only the first five points, then try all 1,024 extensions."""
    points = set(range(6))
    triples = TRIPLES + tuple(p | {5} for p in PAIRS)
    indices = {t: 1 << i for i, t in enumerate(triples)}
    tests = []
    for t in triples:
        probes = [sum(indices[(t - {v}) | {x}] for v in t) for x in points-t]
        tests.append((indices[t], *probes))
    lookup = {(b, x, y, z): w('n3', b, *sorted((x, y, z)))
              for b in (0, 1) for x in range(4) for y in range(4) for z in range(4)}
    for first in prefix_representatives():
        for extension in range(1 << 10):
            mask = first | (extension << 10)
            yield sum(lookup[int(bool(t & mask)), (x & mask).bit_count(),
                             (y & mask).bit_count(), (z & mask).bit_count()]
                      for t, x, y, z in tests)


def minima(case, values):
    dense = case == 'dense'
    a = 17 if dense else case
    need(type(a) is int and 12 <= a <= 17, 'active count')
    need(type(values) is dict and all(type(v) is int for v in values.values()),
         'expected integer coefficients')
    used = set()

    @lru_cache(None)
    def w(name, *args):
        key = ':'.join(map(str, (name,) + args))
        if key in values:
            used.add(key)
            return values[key]
        return 0

    for t in range(16):
        need(w('cap', t) >= 0, 'negative cap multiplier')
        need(not dense or w('cap', t) == 0, 'cap requires degree assumptions')
    spread = [[] for _ in range(15)]
    for c in range(1 if dense else 2, a-2):
        for j in range(14-c):
            k = w('spread', c, j)
            need(k >= 0, 'negative spread multiplier')
            if k:
                spread[c].append((j, k))
    result = {}
    bound = 0
    for name, size, function in [('G', 5, masks), ('V', 1, vertices), ('P', 2, pairs)]:
        for j in range(min(size, 17-a)+1):
            m = min(function(a, j, w, dense))
            result[name+str(j)] = m
            bound += comb(a, size-j) * comb(17-a, j) * m
    result['T'] = min(triples(a, w, spread, dense))
    result['Y'] = min(profiles(a, w, dense))
    result['B'] = min(blocks(a, w, spread, dense))
    bound += 680 * (result['T'] + result['Y']) + 2380 * min(0, result['B'])
    if a == 17:
        result['U'] = min(sixes(w))
        bound += 12376 * result['U']
    need(used == set(values), 'unexpected keys: ' + str(set(values)-used))
    return result, bound


def target(a):
    return 1699 * SCALE // 5 if a == 'dense' else 274 * SCALE


def verify(a, record):
    need(type(record) is dict and set(record) == {'active', 'minima', 'weights', 'lower'},
         'certificate fields')
    need(type(record['active']) is type(a) and record['active'] == a, 'active parameter mismatch')
    need(type(record['lower']) is int and type(record['minima']) is dict and
         all(type(x) is int for x in record['minima'].values()), 'non-integer report')
    m, b = minima(a, record['weights'])
    need(b > target(a), 'insufficient bound')
    need(m == record['minima'] and b == record['lower'], 'incorrect reported data')
    return b


def load(a):
    def unique(items):
        need(len(dict(items)) == len(items), 'duplicate key in input')
        return dict(items)
    name = 'dense' if a == 'dense' else f'a{a}'
    return json.loads((ROOT / 'data' / f'{name}.json').read_text(encoding='utf-8'),
                      object_pairs_hook=unique)


if __name__ == '__main__':
    for a in CASES:
        b = verify(a, load(a))
        print(f'a={a}: {b} > {target(a)}, surplus = {b-target(a)}')
