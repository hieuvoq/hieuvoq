import unittest
from xml.etree import ElementTree as ET

from chase import COLORS, TIER, plan, render_chase


class ChaseTests(unittest.TestCase):
    def check_wave(self, grid, seed):
        loop, meals = plan(grid, seed)
        self.assertEqual(sorted(loop[t] for _, t in meals), sorted(p for p in grid if grid[p]))
        self.assertTrue(all(0 <= s < t < len(loop) or (s, t) == (len(loop)-1, 0) for s, t in meals))
        def lit(i):
            return {loop[t] for s, t in meals if (i-s) % len(loop) < (t-s) % len(loop)}

        for i, head in enumerate(loop):
            prev = loop[i-1]
            self.assertEqual(abs(prev[0]-head[0]) + abs(prev[1]-head[1]), 1)
            body = {loop[i-j] for j in range(len(COLORS))}
            self.assertTrue(body <= grid.keys())
            self.assertEqual(len(body), len(COLORS))
            visible = lit(i)
            self.assertTrue(visible.isdisjoint(body))
            before = lit(i-1)
            self.assertEqual(before - visible, before & {head})
            if head in before:
                self.assertEqual(TIER[grid[head]], min(TIER[grid[p]] for p in before))

    def test_continuous_body_and_priority(self):
        for seed in range(24):
            grid = {(x, y): (x*y + seed) % 5 for x in range(16) for y in range(7)}
            self.check_wave(grid, seed)

    def test_sparse_and_dense_calendars(self):
        grid = {(x, y): 0 for x in range(16) for y in range(7)}
        self.check_wave(grid, 'empty')
        grid[0, 0] = 2
        self.check_wave(grid, 'single')
        grid[1, 0] = 4
        self.check_wave(grid, 'adjacent')
        self.check_wave(dict.fromkeys(grid, 1), 'dense')

    def test_daily_replay(self):
        grid = {(x, y): x % 5 for x in range(16) for y in range(7)}
        self.assertEqual(plan(grid, 'day1'), plan(grid, 'day1'))
        self.assertNotEqual(plan(grid, 'day1'), plan(grid, 'day2'))
        palette = ('empty', 'low', 'med', 'high')
        svg = ET.fromstring(render_chase(grid, 'day1', palette))
        self.assertEqual(len(svg.findall('g[@class="segment"]')), len(COLORS))
        for food in svg.findall('g[@class="food"]'):
            self.assertEqual(food.find('rect').get('fill'), palette[int(food.get('data-tier'))])
            self.assertIsNone(food.find('path'))
            anim = food.find('animate')
            self.assertEqual(anim.get('calcMode'), 'discrete')
            times = list(map(float, anim.get('keyTimes').split(';')))
            self.assertEqual(times, sorted(set(times)))
