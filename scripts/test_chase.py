import unittest
from xml.etree import ElementTree as ET

from chase import COLORS, SLOTS, distance, plan, render_chase


class ChaseTests(unittest.TestCase):
    def test_continuous_body_and_individual_catches(self):
        for seed in range(60):
            grid = {(x, y): ((x*y + seed) % 5 if seed % 2 else 0)
                    for x in range(16) for y in range(7)}
            loop, meals = plan(grid, seed)
            self.assertEqual(len({loop[t] for _, t in meals}), len(meals))
            self.assertTrue(all(0 < s < len(loop) and 0 < t < len(loop) for s, t in meals))

            def visible(tick):
                return {loop[t] for s, t in meals
                        if (tick-s) % len(loop) < (t-s) % len(loop)}

            for i, head in enumerate(loop):
                body = {loop[i-j] for j in range(len(COLORS))}
                self.assertEqual(distance(loop[i-1], head), 1)
                self.assertEqual(len(body), len(COLORS))
                self.assertTrue(body <= grid.keys())
                before, after = visible(i-1), visible(i)
                self.assertIn(len(after), (SLOTS-1, SLOTS))
                self.assertTrue(after.isdisjoint(body))
                self.assertEqual(before - after, before & {head})

    def test_daily_replay(self):
        grid = {(x, y): x % 5 for x in range(16) for y in range(7)}
        self.assertEqual(plan(grid, 'day1'), plan(grid, 'day1'))
        self.assertNotEqual(plan(grid, 'day1'), plan(grid, 'day2'))
        for dark in (True, False):
            svg = ET.fromstring(render_chase(grid, 'day1', dark))
            self.assertEqual(len(svg.findall('g[@class="segment"]')), len(COLORS))
            for food in svg.findall('g[@class="food"]'):
                anim = food.find('animate')
                self.assertEqual(anim.get('calcMode'), 'discrete')
                times = list(map(float, anim.get('keyTimes').split(';')))
                self.assertEqual(times, sorted(set(times)))
