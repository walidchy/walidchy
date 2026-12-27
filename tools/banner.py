"""Draw assets/banner.svg and its still version for reduced motion.

Run: pip install fonttools brotli && python tools/banner.py ../Walid-Chyboub/fonts
"""
import base64
import io
import math
import random
import sys
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont

ASSETS = Path(__file__).resolve().parent.parent / 'assets'
W, H = 1200, 400
CX, CY, R = 925, 200, 158
FRAMES, TURN = 16, 14  # one third of a turn, then the threefold sphere looks the same again
TILT = math.radians(-20)

ROLE = 'Full-Stack Developer · Software & AI Engineer'
NOTE = 'Local AI, web apps and the systems behind them'


def font(folder, name, file, text):
    face = TTFont(folder / file)
    options = subset.Options()
    options.flavor = 'woff2'
    cut = subset.Subsetter(options)
    cut.populate(text=text)
    cut.subset(face)
    face.flavor = 'woff2'
    out = io.BytesIO()
    face.save(out)
    data = base64.b64encode(out.getvalue()).decode()
    return f'@font-face{{font-family:{name};src:url(data:font/woff2;base64,{data}) format("woff2")}}'


def sphere():
    """Points spread over a third of the sphere, repeated three times around its axis."""
    rng = random.Random(9)
    third = []
    while len(third) < 17:
        y, a = rng.uniform(-.95, .95), rng.uniform(0, math.tau / 3)
        r = rng.uniform(.8, 1)
        s = math.sqrt(1 - y * y)
        point = (s * math.cos(a) * r, y * r, s * math.sin(a) * r)
        turns = [spin(q, k * math.tau / 3) for q in third for k in range(3)]
        if all(math.dist(point, q) > .36 for q in turns):
            third.append(point)
    return [spin(p, k * math.tau / 3) for k in range(3) for p in third]


def nearest(points):
    """Join each point to its three nearest, worked out on one third and repeated so the loop has no jump."""
    count, third = len(points), len(points) // 3
    links = set()
    for i in range(third):
        near = sorted(range(count), key=lambda j: math.dist(points[i], points[j]))[1:4]
        for j in near:
            for turn in range(3):
                ends = (i + turn * third) % count, (j + turn * third) % count
                links.add((min(ends), max(ends)))
    return sorted(links)


def spin(p, a):
    x, y, z = p
    return x * math.cos(a) + z * math.sin(a), y, z * math.cos(a) - x * math.sin(a)


def project(p, a):
    x, y, z = spin(p, a)
    y, z = y * math.cos(TILT) - z * math.sin(TILT), y * math.sin(TILT) + z * math.cos(TILT)
    k = 1 / (1 - z * .22)
    return x * R * k, y * R * k, (z + 1) / 2


def animate(name, values, moving):
    if not moving:
        return ''
    return (f'<animate attributeName="{name}" dur="{TURN}s" repeatCount="indefinite" '
            f'values="{";".join(values)}"/>')


def network(moving):
    points = sphere()
    angles = [i / FRAMES * math.tau / 3 for i in range(FRAMES + 1)]
    seen = [[project(p, a) for a in angles] for p in points]

    out = []
    for i, j in nearest(points):
        frames = [f'M{a[0]:.0f} {a[1]:.0f}L{b[0]:.0f} {b[1]:.0f}' for a, b in zip(seen[i], seen[j])]
        depth = [f'{.16 + .74 * ((a[2] + b[2]) / 2) ** 2:.2f}' for a, b in zip(seen[i], seen[j])]
        out.append(f'<path d="{frames[0]}" opacity="{depth[0]}">'
                   f'{animate("d", frames, moving)}{animate("opacity", depth, moving)}</path>')
    lines = f'<g fill="none" stroke="#5DB9FF" stroke-width="1.4">{"".join(out)}</g>'

    out = []
    for track in seen:
        xs, ys = [f'{p[0]:.0f}' for p in track], [f'{p[1]:.0f}' for p in track]
        rs = [f'{1.4 + 3.2 * p[2] ** 2:.1f}' for p in track]
        depth = [f'{.25 + .75 * p[2]:.2f}' for p in track]
        out.append(f'<circle cx="{xs[0]}" cy="{ys[0]}" r="{rs[0]}" opacity="{depth[0]}">'
                   f'{animate("cx", xs, moving)}{animate("cy", ys, moving)}'
                   f'{animate("r", rs, moving)}{animate("opacity", depth, moving)}</circle>')
    return lines + f'<g fill="#C9F4FF">{"".join(out)}</g>'


def turning(seconds, start, end, moving):
    return (f'<animateTransform attributeName="transform" type="rotate" from="{start}" to="{end}" '
            f'dur="{seconds}s" repeatCount="indefinite"/>') if moving else ''


def orbit(rx, ry, angle, seconds, moving):
    path = f'M{-rx} 0A{rx} {ry} 0 0 1 {rx} 0A{rx} {ry} 0 0 1 {-rx} 0Z'
    place = f'<animateMotion dur="{seconds}s" repeatCount="indefinite" path="{path}"/>' if moving else ''
    at = '' if moving else f' transform="translate({rx * .8:.0f} {ry * -.6:.0f})"'
    return (f'<g transform="rotate({angle})"><path d="{path}" fill="none" stroke="url(#rim)" stroke-width="1.4"/>'
            f'<g{at}>{place}<circle r="20" fill="url(#beam)"/><circle r="3.4" fill="#F4F8FF"/></g></g>')


def banner(fonts, moving):
    rng = random.Random(4)
    stars = ''.join(f'<circle cx="{rng.randrange(W)}" cy="{rng.randrange(H)}" r="{rng.choice([.7, .9, 1.2])}" '
                    f'opacity="{rng.choice([.2, .35, .55])}"/>' for _ in range(90))
    letters = [(0, 'M0 0l4 14 5-12 5 12 4-14'), (23, 'M0 14 6.2 0h1.6L14 14M3 9h8'), (42, 'M0 0v14h10'),
               (57, 'M0 0v14'), (62, 'M0 0h5a7 7 0 0 1 0 14H0Z'), (88, 'M12.4 2.55a7 7 0 1 0 0 8.9'),
               (105.4, 'M0 0v14M0 7h11M11 0v14'), (121.4, 'M0 0l6.5 8.2L13 0M6.5 8.2V14'),
               (139.4, 'M0 0h7a3.5 3.5 0 0 1 0 7H0m7 0h.5a3.5 3.5 0 0 1 0 7H0V0'),
               (155.4, 'M0 7a7 7 0 1 0 14 0A7 7 0 0 0 0 7Z'), (174.4, 'M0 0v8.5a5.5 5.5 0 0 0 11 0V0'),
               (190.4, 'M0 0h7a3.5 3.5 0 0 1 0 7H0m7 0h.5a3.5 3.5 0 0 1 0 7H0V0')]
    word = ''.join(f'<path transform="translate({x} 0)" d="{d}"/>' for x, d in letters)
    breath = ('<animate attributeName="opacity" values=".75;1;.75" dur="5s" repeatCount="indefinite"/>'
              if moving else '')
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Walid Chyboub, Full-Stack Developer, Software and AI Engineer">
<style>
{font(fonts, 'SG', 'space-grotesk.woff2', ROLE)}
{font(fonts, 'JB', 'jetbrains-mono.woff2', NOTE)}
.role{{font:500 25px SG,Arial,sans-serif;letter-spacing:.3px}}
.note{{font:400 17px JB,Consolas,monospace}}
</style>
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="22"/></clipPath>
<radialGradient id="aura"><stop stop-color="#1D5BB0" stop-opacity=".75"/><stop offset=".45" stop-color="#143A7C" stop-opacity=".45"/><stop offset="1" stop-color="#060B19" stop-opacity="0"/></radialGradient>
<radialGradient id="eye"><stop offset=".72" stop-color="#050A18"/><stop offset=".86" stop-color="#050A18" stop-opacity=".85"/><stop offset="1" stop-color="#050A18" stop-opacity="0"/></radialGradient>
<radialGradient id="beam"><stop stop-color="#E4FEFF"/><stop offset=".15" stop-color="#60DEFF" stop-opacity=".55"/><stop offset="1" stop-color="#297AFF" stop-opacity="0"/></radialGradient>
<linearGradient id="rim"><stop stop-color="#75F0FF"/><stop offset=".45" stop-color="#317BFF" stop-opacity=".15"/><stop offset="1" stop-color="#A99BFF" stop-opacity=".8"/></linearGradient>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="#060B19"/>
<g fill="#A8CCEA">{stars}</g>
<g transform="translate({CX} {CY})">
<circle r="300" fill="url(#aura)">{breath}</circle>
{network(moving)}
<g fill="none" stroke="#60DEFF"><circle r="180" stroke-width="5" stroke-dasharray="1 8.42" opacity=".45">{turning(120, 0, 360, moving)}</circle><circle r="188" stroke-dasharray="150 200 60 180" opacity=".6">{turning(50, 360, 0, moving)}</circle></g>
{orbit(262, 84, -22, 17, moving)}
{orbit(236, 66, 38, 23, moving)}
<circle r="84" fill="url(#eye)"/>
<g transform="scale(.68) translate(-82.25 -72)"><path fill="#F4F8FF" d="M8 42h15l6 38 19-38h12l5.2 39L56 102h-2.31L49 67l-17 35H18Z"/><path fill="#60DEFF" d="M53.69 102L78.75 51.88A45 45 0 0 1 154.94 44.92L142.96 53.95A30 30 0 0 0 92.17 58.58L70.46 102Z"/><path fill="#60DEFF" d="M89.44 77.12A30 30 0 0 0 142.96 90.05L154.94 99.08A45 45 0 0 1 80.42 95.16Z"/><circle fill="#60DEFF" cx="149" cy="72" r="7.5"/></g>
</g>
<g transform="translate(64 142) scale(2.72)" stroke="#F4F8FF" stroke-width="2.15" stroke-linejoin="round" fill="none">{word}</g>
<text class="role" x="62" y="232" fill="#60DEFF">{ROLE.replace('&', '&amp;')}</text>
<text class="note" x="62" y="270" fill="#9DB4CF">{NOTE}</text>
</g>
</svg>
'''


def main(fonts):
    for name, moving in (('banner.svg', True), ('banner-static.svg', False)):
        (ASSETS / name).write_text(banner(fonts, moving), encoding='utf-8')


if __name__ == '__main__':
    main(Path(sys.argv[1]))
