import json
from collections import deque


def family(radius, copies):
    cycle = list(range(radius + 2))
    hub = radius + 2
    stem = list(range(hub + 1, hub + radius + 1))
    arcs = list(zip(cycle, cycle[1:] + cycle[:1]))
    arcs.append((cycle[0], hub))
    arcs.extend(zip([hub] + stem[:-1], stem))
    branches = []
    for index in range(copies):
        offset = 2 * radius + 3 + index * (2 * radius + 1)
        branch = list(range(offset, offset + radius + 1))
        tail = list(range(offset + radius + 1, offset + 2 * radius + 1))
        arcs.extend(zip([hub] + branch, branch + [hub]))
        arcs.extend(zip([branch[-1]] + tail[:-1], tail))
        branches.append((branch, tail))
    order = 2 * radius + 3 + copies * (2 * radius + 1)
    return order, arcs, cycle, hub, stem, branches


def distances(order, arcs):
    outgoing = [[] for vertex in range(order)]
    for source, target in arcs:
        outgoing[source].append(target)
    matrix = []
    for source in range(order):
        row = [None] * order
        row[source] = 0
        pending = deque([source])
        while pending:
            vertex = pending.popleft()
            for target in outgoing[vertex]:
                if row[target] is None:
                    row[target] = row[vertex] + 1
                    pending.append(target)
        matrix.append(row)
    return matrix


def check_family(radius, copies):
    order, arcs, cycle, hub, stem, branches = family(radius, copies)
    matrix = distances(order, arcs)
    assert len(arcs) == len(set(arcs))
    assert all(source != target for source, target in arcs)
    assert {target for source, target in arcs} == set(range(order))
    deleted = {(cycle[-1], cycle[0])} | {(branch[-1], hub) for branch, tail in branches}
    tree = [arc for arc in arcs if arc not in deleted]
    tree_distances = distances(order, tree)[0]
    assert len(tree) == order - 1
    assert all(distance is not None for distance in tree_distances)
    assert all((tree_distances[source] - tree_distances[target]) % 2 for source, target in arcs)
    cover = {cycle[0], cycle[2], stem[0]}
    for branch, tail in branches:
        cover.update([branch[0], tail[0]])
    assert len(cover) == 3 + 2 * copies
    assert not any(source in cover and target in cover for source, target in arcs)
    assert all(any(matrix[source][target] is not None and matrix[source][target] <= radius
                   for source in cover) for target in range(order))
    predecessors = [{source for source in range(order)
                     if matrix[source][target] is not None and matrix[source][target] <= radius}
                    for target in range(order)]
    assert predecessors[stem[-1]] == {hub, *stem}
    for branch, tail in branches:
        assert predecessors[branch[-2]] == {hub, *branch[:-1]}
        assert predecessors[branch[-1]] == set(branch)
        assert predecessors[tail[-1]] == {branch[-1], *tail}
    for hub_selected in [False, True]:
        if hub_selected:
            excluded = {branch[-1] for branch, tail in branches}
            candidate_sets = [{hub}]
            for branch, tail in branches:
                candidate_sets.extend([predecessors[branch[-1]] - excluded,
                                       predecessors[tail[-1]] - excluded])
        else:
            candidate_sets = [predecessors[stem[-1]] - {hub}]
            for branch, tail in branches:
                candidate_sets.extend([predecessors[branch[-2]] - {hub},
                                       predecessors[tail[-1]] - {hub}])
        assert len(candidate_sets) == 1 + 2 * copies
        assert all(candidate_sets)
        assert not set.union(*candidate_sets).intersection(cycle)
        assert sum(map(len, candidate_sets)) == len(set.union(*candidate_sets))
    gap_numerator = (radius + 1) * len(cover) - order - (radius + 1)
    assert gap_numerator == copies - 1
    return {'radius': radius, 'copies': copies, 'vertices': order,
            'arcs': len(arcs), 'kernel_size': len(cover)}


def exclude_small_covers(order, arcs, radius, limit):
    matrix = distances(order, arcs)
    covers = [sum(1 << target for target in range(order)
                  if row[target] is not None and row[target] <= radius) for row in matrix]
    conflicts = [1 << vertex for vertex in range(order)]
    for source, target in arcs:
        conflicts[source] |= 1 << target
        conflicts[target] |= 1 << source
    predecessors = [[source for source in range(order) if covers[source] & (1 << target)]
                    for target in range(order)]
    complete = (1 << order) - 1
    failed = set()
    nodes = 0

    def search(forbidden, covered, remaining):
        nonlocal nodes
        nodes += 1
        if nodes > 2000000:
            raise RuntimeError('Exact search exceeded its stated node bound')
        if covered == complete:
            return True
        if remaining == 0:
            return False
        state = (forbidden, covered, remaining)
        if state in failed:
            return False
        uncovered = complete ^ covered
        allowed = [vertex for vertex in range(order) if not forbidden & (1 << vertex)]
        maximum_gain = max((bin(covers[vertex] & uncovered).count('1') for vertex in allowed), default=0)
        if maximum_gain * remaining < bin(uncovered).count('1'):
            failed.add(state)
            return False
        candidate_sets = [[vertex for vertex in predecessors[target]
                           if not forbidden & (1 << vertex)]
                          for target in range(order) if uncovered & (1 << target)]
        candidates = min(candidate_sets, key=len)
        if not candidates:
            failed.add(state)
            return False
        candidates.sort(key=lambda vertex: (-bin(covers[vertex] & uncovered).count('1'), vertex))
        for vertex in candidates:
            if search(forbidden | conflicts[vertex], covered | covers[vertex], remaining - 1):
                return True
        failed.add(state)
        return False

    exists = search(0, 0, limit)
    return exists, nodes


def check_hubs(q, r, m, s):
    n = r + s
    selected = {r - 2}
    arcs = []
    paths = []
    for i in range(r + s):
        for _ in range(m if i < r else 1):
            xs = list(range(n, n + 2*q + 1))
            paths.append((i, xs))
            n += len(xs)
            arcs.extend(zip([i] + xs, xs + [(i+1) % (r+s)]))
            arcs.extend((xs[q], j) for j in range(i+1, r))
            selected.update([xs[q]] if i == r-2 else [xs[0], xs[q+1]])
    d = distances(n, arcs)
    assert n == r+s+(r*m+s)*(2*q+1)
    assert all(None not in row for row in d)
    assert all((d[0][a]-d[0][b]) % 2 for a,b in arcs)
    girth = min(d[b][a]+1 for a,b in arcs)
    assert girth == q+2+(s+1)*(2*q+2)
    assert len(selected) == 2*(r*m+s)-m+1
    assert not any(a in selected and b in selected for a,b in arcs)
    assert all(min(d[a][b] for a in selected) <= q for b in range(n))
    for i, xs in paths:
        chain = [i]+xs
        for j in (q, q+1, 2*q+1):
            assert {a for a in range(n) if d[a][chain[j]] <= q} == set(chain[j-q:j+1])
    row = dict(q=q, r=r, m=m, s=s, n=n, girth=girth, kernel_size=len(selected))
    if n <= 35:
        exists, nodes = exclude_small_covers(n, arcs, q, len(selected)-1)
        assert not exists
        row['smaller_kernel_excluded_in_nodes'] = nodes
    return row


def main():
    if not __debug__:
        raise RuntimeError("Run without optimization for assertion checks")
    hubs = [check_hubs(q, r, m, s) for q in [2, 4, 6]
            for r in [2, 3, 4] for m in [1, 2, 3] for s in [0, 1, r]]
    hubs.append(check_hubs(4, 11, 2, 11))
    parameters = [check_family(radius, copies)
                  for radius in [2, 4, 6, 8, 10, 12] for copies in [1, 2, 3, 4, 5]]
    order, arcs, cycle, hub, stem, branches = family(4, 2)
    expected_arcs = [(0, 1), (0, 6), (1, 2), (2, 3), (3, 4), (4, 5), (5, 0),
                     (6, 7), (6, 11), (6, 20), (7, 8), (8, 9), (9, 10),
                     (11, 12), (12, 13), (13, 14), (14, 15), (15, 6), (15, 16),
                     (16, 17), (17, 18), (18, 19), (20, 21), (21, 22), (22, 23),
                     (23, 24), (24, 6), (24, 25), (25, 26), (26, 27), (27, 28)]
    assert set(arcs) == set(expected_arcs)
    exists, nodes = exclude_small_covers(order, arcs, 4, 6)
    assert not exists
    print(json.dumps({'status': 'PASS', 'finite_family_cases': parameters, 'hubs': hubs,
                      'radius_four': {'vertices': order, 'arcs': len(arcs),
                                      'minimum_kernel_size': 7,
                                      'seven_vertex_kernel': [0, 2, 7, 11, 16, 20, 25],
                                      'independent_covers_of_size_at_most_six_exist': exists,
                                      'exact_search_nodes': nodes},
                      'all_parameter_statement': 'Theorem 1, Corollaries 2 and 3 and Proposition 4 have written proofs in note.tex.'},
                     indent=2, sort_keys=True))


if __name__ == '__main__':
    main()

