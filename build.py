"""Rebuild the page from the approved essay using Python 3 (no dependencies)."""
from pathlib import Path
import html, re, argparse

parser = argparse.ArgumentParser()
parser.add_argument(
    "--base-url",
    default="https://meraryr.github.io/What-Remains-When-We-End/",
    help="Public project URL for canonical and social metadata",
)
args = parser.parse_args()

ROOT = Path(__file__).resolve().parent
blocks = (ROOT / 'essay.md').read_text(encoding='utf-8').strip().split('\n\n')


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', s)


anchors = [
    'What if death is not',
    'Our bodies perform',
    'This brings us back to death.',
    'Biological activity leaves consequential physical changes',
    'We imagine ourselves as discrete individuals',
]
starts = [next(i for i, b in enumerate(blocks) if b.startswith(a)) for a in anchors]
labels = ['The Body', 'Awareness and Exchange', 'The Transition', 'The Continuity', 'What Remains']
ids = ['body', 'awareness', 'transition', 'continuity', 'galaxy']

sections = []
for i, (sec_id, label) in enumerate(zip(ids, labels)):
    paras = []
    end_idx = starts[i + 1] if i < 4 else len(blocks)
    for j in range(starts[i], end_idx):
        b = blocks[j]
        cls = []
        if b.startswith('**') and b.endswith('**'):
            cls.append('statement')
        if j == 2:
            cls.append('lead')
        if j == len(blocks) - 2:
            cls.append('final-lead')
        if j == len(blocks) - 1:
            cls.append('final-question')
        attr = f' class="{" ".join(cls)}"' if cls else ''
        paras.append(f'          <p{attr} data-paragraph="{j}">{inline(b)}</p>')
    sections.append(
        f'        <section class="movement movement-{i+1}" id="{sec_id}" aria-label="{label}">\n'
        f'          <div class="movement-marker" aria-hidden="true"><span class="num">0{i+1} / 05</span><span>{label}</span></div>\n'
        f'          <div class="prose">\n' + '\n'.join(paras) + '\n          </div>\n'
        f'        </section>'
    )

base = args.base_url.rstrip('/') + '/' if args.base_url else ''
if base and not base.startswith('https://'):
    raise ValueError('Public base URL must use HTTPS')

social_img = f'{base}assets/social-preview.jpg' if base else 'assets/social-preview.jpg'
canonical_tags = (
    f'<link rel="canonical" href="{html.escape(base, quote=True)}">\n'
    f'<meta property="og:url" content="{html.escape(base, quote=True)}">'
    if base else ''
)

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>What Remains When We End? — Merary Rodríguez</title>
<meta name="description" content="Consciousness, Bioelectricity, and the Architecture of Becoming. An essay by Merary Rodríguez, More Human Than Human Project.">
<meta name="author" content="Merary Rodríguez">
<meta name="theme-color" content="#000000">
<meta property="og:type" content="article">
<meta property="og:title" content="What Remains When We End?">
<meta property="og:description" content="Consciousness, Bioelectricity, and the Architecture of Becoming — Merary Rodríguez">
<meta property="og:image" content="{html.escape(social_img, quote=True)}">
<meta property="og:image:alt" content="What Remains When We End? Original human transformation artwork on black.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="What Remains When We End?">
<meta name="twitter:description" content="An essay by Merary Rodríguez — More Human Than Human Project">
<meta name="twitter:image" content="{html.escape(social_img, quote=True)}">
{canonical_tags}
<link rel="icon" href="assets/icon.png">
<link rel="apple-touch-icon" href="assets/icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@300;400&family=Inter:wght@300;400&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300;1,6..72,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="styles.css">
<script src="script.js" defer></script>
</head>
<body>
  <a class="skip" href="#body">Skip to essay</a>
  <div class="progress-line" id="progress-line" aria-hidden="true"></div>
  <div class="grain" aria-hidden="true"></div>

  <div class="status-bar" id="status-bar" aria-hidden="true">
    <span class="status-dot"></span>
    <span class="status-num" id="status-num">01 / 05</span>
    <span class="status-sep">&middot;</span>
    <span id="status-name">The Body</span>
  </div>

  <div class="layout">
    <div class="stage-col" aria-hidden="true">
      <div class="stage-sticky">
        <div class="stage-frame" id="stage-frame">
          <div class="plates" id="plates">
            <img id="p-body" class="stage-plate" src="assets/stage-1-body.jpg" alt="" fetchpriority="high" decoding="async">
            <img id="p-arch" class="stage-plate" src="assets/stage-2-arch.jpg" alt="" decoding="async">
            <img id="p-skeleton" class="stage-plate" src="assets/stage-3-skeleton.jpg" alt="" decoding="async">
            <img id="p-disperse" class="stage-plate" src="assets/stage-4-disperse.jpg" alt="" decoding="async">
            <img id="p-nebula" class="stage-plate" src="assets/stage-5-nebula.jpg" alt="" decoding="async">
            <img id="p-galaxy" class="stage-plate" src="assets/stage-6-galaxy.jpg" alt="" decoding="async">
          </div>
          <canvas id="mcor-canvas"></canvas>
        </div>
      </div>
    </div>

    <div class="glass-veil" aria-hidden="true"></div>

    <main class="essay-col" id="top">
      <header class="masthead">
        <a href="#top"><strong>More Human Than Human</strong> Project</a>
        <span>Merary Rodr&iacute;guez</span>
      </header>

      <div class="hero" id="sec-hero">
        <div class="eyebrow">Merary Rodr&iacute;guez <span>Independent Researcher</span></div>
        <h1 data-source="title">{inline(blocks[0][2:])}</h1>
        <p class="subtitle" data-source="subtitle">{inline(blocks[1])}</p>
        <a class="scroll-cue" href="#body">Scroll through the transformation</a>
      </div>

      <article aria-label="What Remains When We End?">
{chr(10).join(sections)}
      </article>

      <footer class="coda" id="sec-coda">
        <div class="coda-line"></div>
        <div>Medium-Conditioned Organizational Recurrence &middot; Merary Rodr&iacute;guez</div>
      </footer>
    </main>
  </div>
</body>
</html>
'''

(ROOT / 'index.html').write_text(page, encoding='utf-8')
print(f'Built {len(blocks)-2} original paragraphs in five continuous movements.')
