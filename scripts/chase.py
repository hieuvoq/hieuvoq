"""Plan a daily, tier-ordered chase on the contribution grid."""
from collections import deque
from random import Random

COLORS = ('#ff7364', '#ff9944', '#ffb54c', '#ffcb63', '#ffdd89')
TICK = 0.215
# GitHub uses zero for empty days and four nonzero activity levels.
TIER = (0, 1, 2, 3, 3)


def chase(route, targets, blocked, grid, rng):
    """Find a nearby meal, avoiding the body and any other visible food."""
    queue = deque([(route[-1], [])])
    seen = set(blocked) | set(route[-len(COLORS):])
    while queue:
        cell, steps = queue.popleft()
        if cell in targets:
            return steps
        x, y = cell
        near = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        rng.shuffle(near)
        if len(steps) + len(route) >= 2:
            px, py = (route[-2:] + steps)[-2]
            near.sort(key=lambda p: p != (2*x-px, 2*y-py))
        for p in near:
            if p in grid and p not in seen:
                seen.add(p)
                queue.append((p, steps + [p]))
    return []


def schedule(loop, waves, rng):
    """Spawn cells only after the tail has cleared them, including across the join."""
    length = len(COLORS)
    last = {cell: i-len(loop) for i, cell in enumerate(loop)}
    meals = []
    start = 0
    for hits in waves:
        cursor = start
        for hit in hits:
            for i in range(cursor, hit):
                last[loop[i]] = i
            cell = loop[hit]
            earliest = max(start, last[cell] + length)
            if hit == 0:
                # This meal is caught on the wrap from the final frame to frame zero.
                meals.append((len(loop)-1, 0))
                last[cell] = hit
                cursor = 1
                continue
            if earliest >= hit:
                return []
            # Keep a group lit initially, then introduce more cells as others vanish.
            spawn = earliest
            if rng.random() < 0.5:
                spawn = rng.randint(earliest, max(earliest, hit-5))
            meals.append((spawn, hit))
            last[cell] = hit
            cursor = hit+1
        start = cursor-1
    return meals


def plan(levels, seed):
    rng = Random(seed)
    active = [p for p in levels if levels[p]]
    if not active:
        return [], []
    # Distribute the real days of each tier across waves, visiting each exactly once.
    count = max(1, min(3, len(active)//16))
    for _ in range(50):
        waves = [set() for _ in range(count)]
        rng.shuffle(active)
        for i, p in enumerate(sorted(active, key=lambda p: TIER[levels[p]])):
            waves[i % count].add(p)
        last = max(waves[-1], key=lambda p: TIER[levels[p]])
        path = [last]
        batches = []
        for wave in waves:
            hits = []
            while wave:
                tier = min(TIER[levels[p]] for p in wave)
                targets = {p for p in wave if TIER[levels[p]] == tier}
                if last in targets and len(targets) > 1:
                    targets.remove(last)
                steps = chase(path, targets, wave - targets, levels, rng)
                if not steps:
                    # A later cell may be crossed while still unlit.
                    steps = chase(path, targets, set(), levels, rng)
                if not steps:
                    break
                path.extend(steps)
                wave.remove(path[-1])
                hits.append(len(path)-2)
            if wave:
                break
            batches.append(hits)
        else:
            loop = path[1:]
            length = len(COLORS)
            seam = loop[-length:] + loop[:length]
            if len(loop) <= length or any(len(set(seam[i:i+length])) < length
                                          for i in range(length+1)):
                continue
            meals = schedule(loop, batches, rng)
            if meals:
                return loop, meals
    # A sparse or obstructed grid can lack a safe direct path. Visit its colored
    # cells on separate passes of a closed circuit, still in ascending tier order.
    circuit = [(x, y) for x in range(16) for y in
               (range(1, 7) if x % 2 == 0 else range(6, 0, -1))]
    circuit.extend((x, 0) for x in reversed(range(16)))
    rng.shuffle(active)
    circuit_start = circuit.index(min(active, key=lambda p: TIER[levels[p]]))
    circuit = circuit[circuit_start:] + circuit[:circuit_start]
    loop, hits = [], []
    for tier in sorted({TIER[levels[p]] for p in active}):
        for cell in circuit[1:] + circuit[:1]:
            loop.append(cell)
            if TIER[levels[cell]] == tier:
                hits.append(len(loop)-1)
    return loop, schedule(loop, [hits], rng)


def center(cell):
    x, y = cell
    return f'{82.5 + 29*x} {78 + 30*y}'


def render_chase(levels, seed, palette):
    loop, meals = plan(levels, seed)
    if not meals:
        return ''
    n = len(loop)
    timing = f'dur="{n*TICK:.3f}s" repeatCount="indefinite"'
    parts = ['<g class="snake">']
    for spawn, hit in meals:
        x, y = loop[hit]
        tier = TIER[levels[x, y]]
        period = 1.6 - 0.22*tier
        phase = -0.13 * (hit % 7)
        if not hit:
            times, visible = f'0;{spawn/n:.7f};1', '0;1;0'
        elif not spawn:
            times, visible = f'0;{hit/n:.7f};1', '1;0;0'
        else:
            times, visible = f'0;{spawn/n:.7f};{hit/n:.7f};1', '0;1;0;0'
        parts.append(
            f'<g class="food" data-tier="{tier}">'
            f'<animate attributeName="opacity" calcMode="discrete" values="{visible}" '
            f'keyTimes="{times}" {timing}/>'
            f'<rect x="{70+29*x}" y="{65+30*y}" width="25" height="26" rx="6" fill="{palette[tier]}">'
            f'<animate attributeName="opacity" values="1;.55;1" dur="{period:.2f}s" '
            f'begin="{phase:.2f}s" repeatCount="indefinite"/></rect></g>')
    # One linear interval per square keeps the food, head and tail on the same clock.
    for i in reversed(range(len(COLORS))):
        route = loop[-i:] + loop[:-i] if i else loop
        values = ';'.join(center(cell) for cell in route + route[:1])
        parts += ['<g class="segment">',
                  f'<animateTransform attributeName="transform" type="translate" values="{values}" {timing}/>',
                  f'<rect x="-12" y="-12" width="24" height="24" rx="6" fill="{COLORS[i]}" stroke="#62391a"/>']
        if i == 0:
            parts.append('<circle cx="-4" cy="-2" r="2.6"/><circle cx="4" cy="-2" r="2.6"/>')
        parts.append('</g>')
    return ''.join(parts) + '</g>'
