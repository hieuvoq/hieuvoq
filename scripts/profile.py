"""Render the README from anonymous GitHub calendars. Run python3 scripts/profile.py [output_dir]."""
from datetime import date, timedelta
from html import escape
from html.parser import HTMLParser
from pathlib import Path
import sys
from urllib.request import Request, urlopen
import xml.etree.ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / 'assets'
PERSONAL, WORK = 'hieuvoq', 'hieuvq98'
DAY = timedelta(days=1)


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.days, self.labels = {}, {}
        self.target = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'td' and a.get('data-date') and 'data-level' in a:
            self.days[date.fromisoformat(a['data-date'])] = a['id'], int(a['data-level'])
        if tag == 'tool-tip':
            self.target = a.get('for')

    def handle_data(self, text):
        if self.target and 'contribution' in text:
            count = text.split()[0].replace(',', '')
            self.labels[self.target] = 0 if count == 'No' else int(count)

    def handle_endtag(self, tag):
        if tag == 'tool-tip':
            self.target = None

    def parse(self, html):
        self.feed(html)
        self.close()
        return {d: (self.labels[key], level) for d, (key, level) in self.days.items()}


def calendar(user):
    req = Request(f'https://github.com/users/{user}/contributions',
                  headers={'Accept-Language': 'en-US', 'User-Agent': 'hieuvoq-profile'})
    with urlopen(req, timeout=25) as response:
        return Calendar().parse(response.read().decode())


def rect(x, y, w, h, fill, r=12, stroke='none'):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" '
            f'fill="{fill}" stroke="{stroke}"/>')


def label(x, y, text, color, size=16, weight=500, anchor='start', font='mono'):
    return (f'<text x="{x}" y="{y}" class="{font}" fill="{color}" font-size="{size}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(text))}</text>')


def terminal(mobile):
    width = 430 if mobile else 600
    cyan, dim, white, honey = '#58e5ce', '#a6bdd3', '#edf6ff', '#ffcc79'
    p = [rect(1, 1, width-2, 360, '#0b1929', 18, '#28435a'),
         f'<path d="M2 46H{width-2}" stroke="#294357"/>']
    for x, c in zip([25, 45, 65], ['#ff737a', '#ffcb65', '#4fd6a4']):
        p.append(f'<circle cx="{x}" cy="24" r="6" fill="{c}"/>')
    p += [label(88, 30, 'hieuvoq@defi', cyan, 16, 700),
          label(width-26, 30, '~/backend', dim, 15, 500, 'end'),
          label(26, 81, '❯ whoami', cyan, 17, 700),
          label(26, 118, 'Hieu Vo', white, 23 if mobile else 28, 700),
          label(143 if mobile else 168, 117, '// Backend Blockchain', honey, 18 if mobile else 21, 700),
          f'<path d="M26 138H{width-26}" stroke="#365469"/>']
    lines = [('Focus', 'DEX routing · Swap simulation'),
             ('Build', 'Indexers · Pricing · Alerts' if mobile else 'Indexers · Pricing APIs · RPC alerts'),
             ('Stack', 'Go · Node.js · TypeScript'),
             ('Chains', 'EVM · Sui'),
             ('Contracts', 'Solidity · Move')]
    for i, (key, value) in enumerate(lines):
        y = 171 + i * 32
        p += [label(20 if mobile else 26, y, key, cyan, 16, 700),
              label(119 if mobile else 149, y, value, white, 16 if mobile else 17)]
    p += [label(26, 338, '❯', cyan, 18), label(49, 338, 'ls ~/projects', dim, 16),
          '<g class="cursor">' + rect(188, 324, 9, 17, cyan, 1) + '</g>']
    return ''.join(p)


class Profile:
    def __init__(self, personal, work, dark):
        if abs(max(personal) - max(work)) > DAY:
            raise ValueError('Public calendars do not cover the same period')
        self.end = min(max(personal), max(work))
        days = [self.end - i * DAY for i in reversed(range(365))]
        self.accounts = []
        for name, data in [(PERSONAL, personal), (WORK, work)]:
            values = [data[d][0] for d in days]  # Missing dates must fail before publication.
            self.accounts.append((name, values))
        self.work = work
        self.dark = dark
        if dark:
            self.bg, self.tile, self.border = '#101e2f', '#15283d', '#29435c'
            self.ink, self.dim, self.teal, self.blue = '#eff6ff', '#aec5dc', '#56e0c9', '#79bfff'
            self.levels = ['#20364b', '#185f62', '#188a81', '#24b8a6', '#64ebcb']
        else:
            self.bg, self.tile, self.border = '#f4fafc', '#ffffff', '#cbdee8'
            self.ink, self.dim, self.teal, self.blue = '#0b213a', '#425e76', '#00776c', '#1565a8'
            self.levels = ['#e0edf1', '#a0e4d6', '#4bcbba', '#10988d', '#00695e']

    def panel(self, w, h, title, note):
        return [rect(1, 1, w-2, h-2, self.bg, 18, self.border),
                label(23, 38, '✦ ' + title, self.teal, 17, 700),
                label(w-23, 38, note, self.dim, 14, 500, 'end')]

    def activity(self):
        p = self.panel(430, 362, 'GITHUB', 'Last 365 days')
        for i, (name, values) in enumerate(self.accounts):
            y, accent = 57 + 133*i, (self.blue, self.teal)[i]
            p += [rect(20, y, 390, 122, self.tile, 12, self.border),
                  label(36, y+29, '@' + name, accent, 17, 700),
                  label(392, y+29, ('PERSONAL', 'WORK')[i], self.dim, 14, 600, 'end'),
                  label(36, y+72, f'{sum(values):,}', self.ink, 30, 700),
                  label(36, y+99, 'Contributions', self.dim, 15, font='sans'),
                  label(175, y+72, sum(v > 0 for v in values), self.ink, 30, 700),
                  label(175, y+99, 'Active days', self.dim, 15, font='sans')]
            # Each small chart uses its own peak as the scale.
            weeks = [sum(values[k:k+7]) for k in range(365-84, 365, 7)]
            for j, v in enumerate(weeks):
                h = 3 + round(46 * v / max(1, max(weeks)))
                p.append(rect(276+j*10, y+98-h, 7, h, accent if v else self.border, 2))
        p.append(label(215, 340, f'As of {self.end}  ·  Bars show 12 weeks', self.dim, 14, 500, 'middle'))
        return ''.join(p)

    def stack(self):
        p = self.panel(430, 340, 'TECH STACK', 'Backend & DeFi')
        items = [('go', 'Go', '#00aace'), ('nodedotjs', 'Node.js', '#54a443'),
                 ('typescript', 'TypeScript', '#3789df'), ('grpc', 'gRPC', self.teal),
                 ('ethereum', 'EVM', '#7588f8'), ('solidity', 'Solidity', self.ink),
                 ('sui', 'Sui', '#489ee7'), ('docker', 'Docker', '#2098f5'),
                 ('mongodb', 'MongoDB', '#25ae64'), ('redis', 'Redis', '#ed514c'),
                 ('postgresql', 'PostgreSQL', '#539ad2' if self.dark else '#36658b'),
                 ('apachekafka', 'Kafka', self.ink)]
        for i, (slug, name, color) in enumerate(items):
            x, y = 19 + (i % 4)*100, 56 + (i // 4)*90
            p.append(rect(x, y, 92, 82, self.tile, 11, self.border))
            if slug == 'grpc':
                p.append(f'<g transform="translate({x+26} {y+11})" stroke="{color}" '
                         'stroke-width="3" stroke-linecap="round" stroke-linejoin="round" fill="none">'
                         '<path d="M2 10H38L31 3M38 26H2L9 33"/></g>')
            else:
                icon = ET.parse(ASSETS / 'icons' / (slug + '.svg'))
                path = icon.find('{http://www.w3.org/2000/svg}path').attrib['d']
                p.append(f'<path transform="translate({x+28} {y+11}) scale(1.5)" fill="{color}" d="{escape(path)}"/>')
            p.append(label(x+46, y+68, name, self.ink, 14, 600, 'middle', 'sans'))
        return ''.join(p)

    def snake(self, mobile):
        if mobile:
            p = [rect(1, 1, 598, 338, self.bg, 18, self.border),
                 label(25, 39, '✦ CONTRIBUTION SNAKE', self.teal, 21, 700),
                 label(573, 39, f'@{WORK} · 16 weeks', self.dim, 19, 500, 'end')]
        else:
            p = self.panel(600, 340, 'CONTRIBUTION SNAKE', f'@{WORK} · 16 weeks')
        size = 19 if mobile else 14
        # Sixteen complete rolling weeks, with the most recent day at bottom right.
        start = self.end - 111 * DAY
        for x in range(16):
            for y in range(7):
                level = self.work[start + DAY * (7*x+y)][1]
                p.append(rect(70+29*x, 65+30*y, 25, 26, self.levels[level], 6))
        for i in range(7):
            d = start + i * DAY
            if d.weekday() in (0, 2, 4):
                weekday = ('Mon', 'Wed', 'Fri')[d.weekday()//2]
                p.append(label(56, 83+30*i, weekday, self.dim, size, 500, 'end'))
        # The closed path visits every cell once, returning along the top row.
        route = [(x, y) for x in range(16) for y in
                 (range(1, 7) if x%2 == 0 else range(6, 0, -1))]
        route += [(x, 0) for x in reversed(range(16))]
        path = 'M' + ' L'.join(f'{82.5+29*x},{78+30*y}' for x,y in route) + ' Z'
        p.append('<g class="snake">')
        for i, c in enumerate(['#ff7364','#ff9944','#ffb54c','#ffcb63','#ffdd89']):
            p.append('<g>' + rect(-12,-12,24,24,c,6,'#62391a'))
            if i == 0:
                p.append('<circle cx="-4" cy="-2" r="2.6"/><circle cx="4" cy="-2" r="2.6"/>')
            p.append(f'<animateMotion path="{path}" dur="27s" begin="{-6+i*(27/112):.4f}s" repeatCount="indefinite"/></g>')
        p += ['</g>', label(20, 313, 'Less', self.dim, size)]
        for i,c in enumerate(self.levels):
            p.append(rect(73+19*i,300,15,15,c,3))
        p += [label(175, 313, 'More', self.dim, size),
              label(574, 313, str(self.end), self.dim, size, 500, 'end')]
        return ''.join(p)

    def render(self, mobile):
        if mobile:
            w, h = 600, 1878
            positions = [(0,0,600/430), (0,523,600/430), (0,1046,600/430), (0,1538,1)]
        else:
            w, h = 1048, 720
            positions = [(0,0,1), (618,0,1), (0,380,1), (448,380,1)]
        blocks = [terminal(mobile), self.activity(), self.stack(), self.snake(mobile)]
        content = ''.join(f'<g transform="translate({x} {y}) scale({s})">{block}</g>\n'
                          for (x,y,s), block in zip(positions, blocks))
        return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img">
<title>Hieu Vo · Backend Blockchain · Go, Node.js, EVM and Sui</title>
<style>
.mono {{font-family:'SFMono-Regular',Consolas,'Liberation Mono',monospace}}
.sans {{font-family:Arial,Helvetica,sans-serif}}
@keyframes blink {{50% {{opacity:0}}}}
.cursor {{animation:blink 1.3s steps(1) infinite}}
@media (prefers-reduced-motion:reduce) {{.snake {{display:none}} .cursor {{animation:none}}}}
</style>
{content}</svg>
"""


def generate(personal, work, out):
    files = {}
    for dark in (False, True):
        profile = Profile(personal, work, dark)
        for mobile in (False, True):
            name = 'profile-' + ('dark' if dark else 'light') + ('-mobile' if mobile else '')
            svg = profile.render(mobile)
            ET.fromstring(svg)
            files[name] = svg
    for name, svg in files.items():
        (out / (name + '.svg')).write_text(svg, encoding='utf-8')


if __name__ == '__main__':
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('dist')
    output.mkdir(exist_ok=True)
    generate(calendar(PERSONAL), calendar(WORK), output)
