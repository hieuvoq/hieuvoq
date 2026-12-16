"""Plan a repeatable chase on the public contribution grid and render it as SVG."""
from collections import deque
from random import Random

COLORS = ('#ff7364', '#ff9944', '#ffb54c', '#ffcb63', '#ffdd89')
MEALS = 16
SLOTS = 5
TICK = 0.215


def distance(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])


def chase(route, target, blocked, grid):
    """Shortest clear route to this meal, preferring to continue straight."""
    queue = deque([(route[-1], [])])
    seen = set(blocked) | set(route[-len(COLORS):])
    while queue:
        cell, steps = queue.popleft()
        if cell == target:
            return steps
        x, y = cell
        near = [(x+1, y), (x-1, y), (x, y+1), (x, y-1)]
        if len(steps) + len(route) >= 2:
            px, py = (route[-2:] + steps)[-2]
            near.sort(key=lambda p: p != (2*x-px, 2*y-py))
        for p in near:
            if p in grid and p not in seen:
                seen.add(p)
                queue.append((p, steps + [p]))
    return []


def plan(levels, seed):
    rng = Random(seed)
    # Reserve each destination so a later meal can never be crossed early.
    for attempt in range(120):
        # Fewer targets leave extra escape lanes on tightly clustered calendars.
        count = MEALS - 3 * (attempt // 40)
        foods = []
        available = list(levels)
        for _ in range(count):
            cells = available
            if foods:
                cells = [p for p in cells if 4 <= distance(foods[-1], p) <= 10]
            if len(foods) == count-1:
                cells = [p for p in cells if 4 <= distance(foods[0], p) <= 10]
            if not cells:
                break
            weights = [(1 + levels[p])**2 for p in cells]
            foods.append(rng.choices(cells, weights=weights)[0])
            available = [p for p in available if distance(p, foods[-1]) > 1]
        if len(foods) != count:
            continue

        path, hits = [foods[0]], []
        for target in foods[1:] + foods[:1]:
            steps = chase(path, target, set(foods) - {target}, levels)
            if not steps or len(steps) > 14:
                break
            path.extend(steps)
            hits.append(len(path)-1)
        else:
            # Validate the join before rotating to start one tick after a catch.
            length = len(COLORS)
            seam = path[-length:-1] + path[:length-1]
            if any(len(set(seam[i:i+length])) < length for i in range(length-1)):
                continue
            loop = path[1:]
            eaten = [t-1 for t in hits]
            # Each catch frees a slot. Refill it at a different cell a few ticks later.
            meals = [((eaten[i-SLOTS] + rng.randint(2, 3)) % len(loop), t)
                     for i, t in enumerate(eaten)]
            return loop, meals
    raise ValueError('Could not create a collision-free loop')


def center(cell):
    x, y = cell
    return f'{82.5 + 29*x} {78 + 30*y}'


def render_chase(levels, seed, dark):
    loop, meals = plan(levels, seed)
    n = len(loop)
    timing = f'dur="{n*TICK:.3f}s" repeatCount="indefinite"'
    parts = ['<g class="snake">']
    for spawn, hit in meals:
        cell = loop[hit]
        level = levels[cell]
        a, b = sorted((spawn/n, hit/n))
        visible = '0;1;0;0' if spawn < hit else '1;0;1;1'
        period = 1.18 - 0.11*level
        phase = -0.13 * (hit % 7)
        rim = '#ffeafa' if dark else '#781344'
        parts.append(
            f'<g class="food" transform="translate({center(cell)})">'
            f'<animate attributeName="opacity" calcMode="discrete" values="{visible}" '
            f'keyTimes="0;{a:.7f};{b:.7f};1" {timing}/>'
            f'<g opacity="{0.72 + level*0.07:.2f}">'
            f'<circle fill="#ff4095" r="11"><animate attributeName="opacity" '
            f'values=".15;.85;.15" dur="{period:.2f}s" begin="{phase:.2f}s" repeatCount="indefinite"/></circle>'
            f'<path fill="#ff337e" stroke="{rim}" stroke-width="1.6" '
            'd="M0 -9 L3 -3 9 0 3 3 0 9 -3 3 -9 0 -3 -3 Z">'
            f'<animateTransform attributeName="transform" type="scale" values=".73;1.12;.73" '
            f'dur="{period:.2f}s" begin="{phase:.2f}s" repeatCount="indefinite"/></path>'
            '<circle r="2.6" fill="#fff9c8"/></g></g>')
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
