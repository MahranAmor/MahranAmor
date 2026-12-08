"""Builds assets/header.svg: the animated banner at the top of the profile README.

Edit NAME, PLACE or ROLES, then run:  python assets/make_header.py
Pure SVG + SMIL (no external service, no web font), so it renders in GitHub's image proxy.
"""
from pathlib import Path

NAME = "Mahrane Amor"
PLACE = "AI Engineer · MLOps  —  final-year student, Monastir, Tunisia"
ROLES = [
    "Shipping ML models to Kubernetes",
    "Drift-triggered retraining: DVC + MLflow",
    "Multi-agent LLM systems, 100% local",
    "Evaluation first: sealed tests, real baselines",
]
W, H = 1000, 240
FS = 22                 # role font size (monospace)
CW = FS * 0.6           # monospace character width
SLOT = 4.0              # seconds per role
TYPE, ERASE = 1.4, 0.5  # typing and erasing time inside a slot

T = SLOT * len(ROLES)


def role_anim(i: int, text: str) -> str:
    n = len(text)
    w = n * CW
    x0 = W / 2 - w / 2
    t0 = i * SLOT
    times, widths = [0.0], [0.0]
    for k in range(1, n + 1):                       # type, one character per step
        times.append(t0 + TYPE * k / n)
        widths.append(k * CW)
    t_er = t0 + SLOT - ERASE - 0.2
    ks = list(range(n - 2, 0, -2)) + [0]            # erase, two characters per step, down to empty
    for j, k in enumerate(ks, 1):
        times.append(t_er + ERASE * j / len(ks))
        widths.append(k * CW)
    times.append(T)
    widths.append(0.0)
    if times[1] == 0.0:
        times[1] = 0.001
    kt = ";".join(f"{t / T:.4f}" for t in times)
    wv = ";".join(f"{v:.1f}" for v in widths)
    cx = ";".join(f"{x0 + v + 2:.1f}" for v in widths)
    # the cursor shows only while this role is being typed, shown or erased
    cur_op = ";".join("1" if (t0 <= t < t_er + ERASE and (v > 0 or t == t0)) else "0"
                      for t, v in zip(times, widths))
    y = 178
    return f'''
  <clipPath id="c{i}"><rect x="{x0:.1f}" y="{y - FS}" height="{FS + 8}" width="0">
    <animate attributeName="width" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{wv}"/>
  </rect></clipPath>
  <text x="{x0:.1f}" y="{y}" class="role" clip-path="url(#c{i})" textLength="{w:.1f}" lengthAdjust="spacingAndGlyphs">{text}</text>
  <rect y="{y - FS + 2}" width="3" height="{FS + 2}" fill="#7dd3fc" opacity="0">
    <animate attributeName="x" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{cx}"/>
    <animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" keyTimes="{kt}" values="{cur_op}"/>
  </rect>'''


# a small network of nodes drifting on both sides
NODES = [(70, 60, 6), (150, 120, 7), (95, 190, 5), (210, 70, 4), (200, 205, 5),
         (930, 70, 6), (850, 135, 7), (905, 195, 5), (790, 60, 4), (805, 208, 5)]
EDGES = [(0, 1), (1, 2), (1, 3), (1, 4), (3, 0), (5, 6), (6, 7), (6, 8), (6, 9), (8, 5)]


def network() -> str:
    out = []
    for k, (a, b) in enumerate(EDGES):
        (x1, y1, _), (x2, y2, _) = NODES[a], NODES[b]
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="edge">'
                   f'<animate attributeName="stroke-opacity" values="0.15;0.45;0.15" dur="{3 + k % 4}s" '
                   f'repeatCount="indefinite"/></line>')
    for k, (x, y, r) in enumerate(NODES):
        d = 4 + k % 3
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" class="node">'
                   f'<animate attributeName="cy" values="{y};{y - 6};{y}" dur="{d}s" repeatCount="indefinite"/>'
                   f'<animate attributeName="r" values="{r};{r + 1.5};{r}" dur="{d}s" repeatCount="indefinite"/></circle>')
    # a pulse travelling along two edges
    for a, b, dur in [(0, 1, 2.6), (6, 8, 3.1)]:
        (x1, y1, _), (x2, y2, _) = NODES[a], NODES[b]
        out.append(f'<circle r="3" fill="#e0f2fe"><animateMotion dur="{dur}s" repeatCount="indefinite" '
                   f'path="M{x1},{y1} L{x2},{y2}"/></circle>')
    return "\n  ".join(out)


svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{NAME}: {PLACE}">
  <title>{NAME}</title>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b1023"><animate attributeName="stop-color" values="#0b1023;#111a3d;#0b1023" dur="10s" repeatCount="indefinite"/></stop>
      <stop offset="55%" stop-color="#1e3a8a"><animate attributeName="stop-color" values="#1e3a8a;#4c1d95;#1e3a8a" dur="10s" repeatCount="indefinite"/></stop>
      <stop offset="100%" stop-color="#0e7490"><animate attributeName="stop-color" values="#0e7490;#1d4ed8;#0e7490" dur="10s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="nameg" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="50%" stop-color="#bae6fd"><animate attributeName="offset" values="0;1;0" dur="6s" repeatCount="indefinite"/></stop>
      <stop offset="100%" stop-color="#ffffff"/>
    </linearGradient>
  </defs>
  <style>
    .name {{ font: 700 56px 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; letter-spacing: 1px; }}
    .place {{ font: 400 18px 'Segoe UI', Ubuntu, 'Helvetica Neue', Arial, sans-serif; fill: #cbd5e1; letter-spacing: 0.5px; }}
    .role {{ font: 500 {FS}px Consolas, 'DejaVu Sans Mono', 'Courier New', monospace; fill: #7dd3fc; }}
    .edge {{ stroke: #93c5fd; stroke-width: 1.2; }}
    .node {{ fill: #38bdf8; fill-opacity: 0.75; }}
  </style>
  <rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
  {network()}
  <text x="{W / 2}" y="98" text-anchor="middle" class="name" fill="url(#nameg)">{NAME}
    <animate attributeName="opacity" values="0;1" dur="1.2s" fill="freeze"/>
  </text>
  <text x="{W / 2}" y="132" text-anchor="middle" class="place">{PLACE}</text>
  {"".join(role_anim(i, r) for i, r in enumerate(ROLES))}
</svg>
'''

out = Path(__file__).with_name("header.svg")
out.write_text(svg, encoding="utf-8")
print(out, len(svg), "bytes")
