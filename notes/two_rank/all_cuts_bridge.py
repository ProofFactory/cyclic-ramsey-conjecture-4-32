"""Replay the strengthened cyclic two-stack tests for every eligible pair."""
import json
import lzma
import sys
from functools import lru_cache
from pathlib import Path

from all_cuts import check

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT.parent / 'propagation'))
from check_two_stacks import residual


@lru_cache(None)
def allowed(b, left, right):
    return set(residual(3, b, left, right))


def violation_count(b, model):
    n = 5 * (b-1) + 2
    count = 0
    for total in (n-1, n):
        for left in range(3, total - 2):
            right = total - left
            for i in range(n):
                for j in {(i+left) % n, (i+left+n-total) % n}:
                    if max(int(model['depth'][i][left-1]), int(model['depth'][j][right-1])) >= 3:
                        continue
                    p, s = int(model['path'][i][left-1]), int(model['path'][j][right-1])
                    count += (p, s) not in allowed(b, left, right)
    return count


def blue_failure(b, model):
    """First distance radius whose forced-blue graph has a cyclic b-path."""
    D = [[0] + [int(x) for x in row] for row in model['depth']]
    n = len(D)
    graph = set()
    for radius in range(1, n//2+1):
        for i in range(n):
            j = (i+radius) % n
            if (D[i][radius+1] == D[(i+1) % n][radius-1] or
                D[j][n-radius+1] == D[(j+1) % n][n-radius-1]):
                graph.add(tuple(sorted((i, j))))
        for i in range(n):
            paths = {}
            for k in range(n):
                v = (i+k) % n
                prior = (p for u, p in paths.items() if tuple(sorted((u,v))) in graph)
                paths[v] = max(prior, key=len, default=()) + (v,)
                if len(paths[v]) == b:
                    return radius, paths[v]
    raise AssertionError('canonical coloring avoids both targets')


def load(name):
    with lzma.open(ROOT / name, 'rt') as stream:
        return json.load(stream)


if __name__ == '__main__':
    original = load('all_cuts_models.json.xz')
    repaired = load('all_cuts_repaired.json.xz')
    zeros = []
    for b in range(5, 11):
        model = original[str(b)]
        original_count = violation_count(b, model)
        chosen = repaired.get(str(b), model)
        n, short_blue_edges = check(3, b, chosen)
        count = violation_count(b, chosen)
        radius, path = blue_failure(b, chosen)
        print(f'b={b}, original violations={original_count}, final={count}, '
              f'short blue edges={short_blue_edges}, first forbidden radius={radius}, path={path}')
        zeros.append(count)
    assert zeros == [0, 0, 0, 0, 0, 94]
