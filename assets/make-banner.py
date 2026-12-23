"""Writes banner-dark.svg and banner-light.svg: the way from a commit to a running release."""
import pathlib

STEPS = [('Commit', 'GitHub'), ('Test', 'every pull request'), ('Scan', 'SonarQube, Trivy'),
         ('Sign', 'Cosign, SBOM'), ('Canary', 'Argo Rollouts'), ('Live', 'Kubernetes')]
THEMES = {
    'dark': dict(bg='#0d1117', card='#161b22', line='#30363d', text='#f0f6fc', muted='#9198a1', ok='#3fb950', warn='#d29922'),
    'light': dict(bg='#ffffff', card='#f6f8fa', line='#d1d9e0', text='#1f2328', muted='#59636e', ok='#1a7f37', warn='#9a6700'),
}
FIRST, GAP, Y, LOOP = 95, 162, 226, 7  # LOOP: seconds for one trip


def banner(c):
    last = FIRST + GAP * (len(STEPS) - 1)
    out = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 330" role="img" aria-label="Abhinav. DevOps, Flutter, Backend. Commit, test, scan, sign, canary, live.">
<style>
  text {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif; fill: {c['text']}; }}
  .muted {{ fill: {c['muted']}; }}
  @media (prefers-reduced-motion: reduce) {{ .moves {{ display: none; }} }}
</style>
<rect x="1" y="1" width="998" height="328" rx="14" fill="{c['card']}" stroke="{c['line']}"/>
<text x="48" y="78" font-size="46" font-weight="700">Abhinav</text>
<text x="48" y="114" font-size="22" class="muted">DevOps  |  Flutter  |  Backend</text>
<path d="M{FIRST} {Y}H{last}" stroke="{c['line']}" stroke-width="4"/>''']
    canary = FIRST + GAP * 4
    out.append(f'''<path d="M{canary} {Y - 26}V150" stroke="{c['warn']}" stroke-width="2" stroke-dasharray="4 5"/>
<rect x="{canary - 134}" y="112" width="268" height="38" rx="19" fill="{c['bg']}" stroke="{c['warn']}" stroke-width="1.5"/>
<text x="{canary}" y="137" font-size="17" text-anchor="middle">Bad release? Back in 21 s</text>''')
    for i, (name, tool) in enumerate(STEPS):
        x, colour = FIRST + GAP * i, c['warn'] if name == 'Canary' else c['ok']
        at = i / (len(STEPS) - 1) * 0.8  # the trip takes 80% of the loop, then a pause
        a, b = max(at - 0.001, 0.0001), min(at + 0.12, 0.999)
        out.append(f'''<circle cx="{x}" cy="{Y}" r="22" fill="{c['bg']}" stroke="{colour}" stroke-width="3"/>
<circle class="moves" cx="{x}" cy="{Y}" r="22" fill="{colour}" opacity="0"><animate attributeName="opacity" dur="{LOOP}s" repeatCount="indefinite" keyTimes="0;{a:.4f};{a + 0.0005:.4f};{b:.4f};1" values="0;0;.45;0;0"/></circle>
<path d="M{x - 8} {Y}l6 6l11 -12" fill="none" stroke="{colour}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"/>
<text x="{x}" y="{Y + 52}" font-size="20" font-weight="600" text-anchor="middle">{name}</text>
<text x="{x}" y="{Y + 76}" font-size="15" text-anchor="middle" class="muted">{tool}</text>''')
    out.append(f'''<circle class="moves" r="6" fill="{c['text']}"><animateMotion dur="{LOOP}s" repeatCount="indefinite" calcMode="linear" keyPoints="0;1;1" keyTimes="0;.8;1" path="M{FIRST} {Y}H{last}"/></circle>
</svg>
''')
    return '\n'.join(out)


for theme, colours in THEMES.items():
    pathlib.Path(__file__).with_name(f'banner-{theme}.svg').write_text(banner(colours))
