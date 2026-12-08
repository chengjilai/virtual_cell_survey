#!/usr/bin/env python3
"""Generate the three vector schematics used in the virtual-cell survey.

The SVG files use a 170 mm canvas and a matching viewBox in millimetres.
One drawing unit therefore equals one millimetre at final size.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent
W, H = 170, 50
NAVY = "#111111"
TEAL = "#111111"
SKY = "#FFFFFF"
SLATE = "#111111"
AMBER = "#111111"
WHITE = "#FFFFFF"

DEFS = f"""
<defs>
  <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="2.6" markerHeight="2.6" orient="auto-start-reverse"
          markerUnits="userSpaceOnUse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="{NAVY}"/>
  </marker>
  <marker id="arrow-teal" viewBox="0 0 10 10" refX="9" refY="5"
          markerWidth="2.6" markerHeight="2.6" orient="auto-start-reverse"
          markerUnits="userSpaceOnUse">
    <path d="M 0 0 L 10 5 L 0 10 z" fill="{TEAL}"/>
  </marker>
  <style>
    text {{ font-family: Arial, Helvetica, sans-serif; fill: {NAVY}; }}
    .title {{ font-size: 2.47px; font-weight: 700; }}
    .label {{ font-size: 2.45px; }}
    .category {{ font-size: 2.45px; font-weight: 700; }}
    .small {{ font-size: 2.10px; }}
    .white {{ fill: {WHITE}; }}
    .muted {{ fill: {SLATE}; }}
  </style>
</defs>
"""


def text(x, y, value, cls="label", anchor="middle", extra=""):
    sizes = {"title": 2.47, "label": 2.45, "category": 2.45, "small": 2.10}
    size = sizes.get(cls.split()[0], 2.45)
    return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}" '
            f'font-size="{size}" {extra}>{escape(value)}</text>')


def subtext(x, y, base, sub, cls="small", anchor="middle"):
    sizes = {"title": 2.47, "label": 2.45, "category": 2.45, "small": 2.10}
    size = sizes.get(cls.split()[0], 2.45)
    return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}" '
            f'font-size="{size}">{escape(base)}'
            f'<tspan baseline-shift="sub" font-size="{size}">{escape(sub)}</tspan>'
            f'</text>')


def box(x, y, w, h, fill=WHITE, stroke=NAVY, rx=0.0, sw=0.35):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')


def path(d, marker="arrow", stroke=NAVY, sw=0.55, dash=None):
    dsh = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<path d="{d}" fill="none" stroke="{stroke}" stroke-width="{sw}" '
            f'marker-end="url(#{marker})"{dsh}/>')


def write_svg(name, height, body):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="170mm" height="{height}mm" '
           f'viewBox="0 0 170 {height}" role="img">\n{DEFS}\n{body}\n</svg>\n')
    (OUT / name).write_text(svg, encoding="utf-8")


# Figure 1: operational task definition.
b = [
    '<g id="inputs">',
    text(24, 6.2, "Inputs", "title"),
    '<g id="control-cells">',
    box(5, 10, 38, 10, fill=SKY),
    text(24, 14.2, "Control cells", "label"),
    subtext(24, 17.3, "X", "c"),
    '</g>',
    '<g id="perturbation">',
    box(5, 25, 38, 10, fill=SKY),
    text(24, 29.2, "Perturbation P", "label"),
    text(24, 32.3, "dose, time", "small"),
    '</g>',
    '</g>',
    '<g id="model">',
    box(65, 17.5, 35, 10, fill="#F2F2F2", stroke=NAVY, sw=0.55),
    text(82.5, 21.7, "Response model", "label"),
    subtext(82.5, 24.8, "f", "θ", "small"),
    '</g>',
    '<g id="evaluation">',
    text(144, 6.2, "Evaluation", "title"),
    '<g id="predicted-response">',
    box(125, 10, 38, 10),
    text(144, 14.2, "Predicted response", "label"),
    subtext(144, 17.3, "p̂", "θ"),
    '</g>',
    '<g id="observed-response">',
    box(125, 25, 38, 10),
    text(144, 29.2, "Observed response", "label"),
    text(144, 32.3, "p(Y | c, P)", "small"),
    '</g>',
    '</g>',
    '<g id="connectors">',
    path("M 43 15 L 65 22.5"),
    path("M 43 30 L 65 22.5"),
    path("M 100 22.5 L 125 15"),
    path("M 144 20 L 144 25", marker="arrow-teal", stroke=TEAL, dash="1.2 1.0"),
    '</g>',
    text(148, 23.4, "compare", "small", anchor="start"),
]
write_svg("fig1_task.svg", H, "\n".join(b))

# Figure 2: taxonomy. A header plus six peer categories avoids connectors
# crossing category labels and makes the grouping explicit without implying
# a causal or sequential relation.
b = [
    '<g id="taxonomy-root">',
    text(5, 8.0, "Perturbation response prediction", "title", anchor="start"),
    f'<path d="M 5 11 L 165 11" fill="none" stroke="{NAVY}" stroke-width="0.35"/>',
    '</g>',
]
items = [
    (5, 20, "Latent generative models", "scGen, CPA"),
    (60, 20, "Optimal transport", "CellOT"),
    (115, 20, "Graph and knowledge models", "GEARS, TxPert"),
    (5, 39, "Single-cell foundation models", "Geneformer, scGPT, STATE"),
    (60, 39, "Cross-context transfer", "reference transfer, statistics"),
    (115, 39, "Temporal and world models", "PerturbGen, world models"),
]
for i, (x, y, title, sub) in enumerate(items, 1):
    b += [
        f'<g id="category-{i}">',
        text(x, y + 3.0, title, "category", anchor="start"),
        text(x, y + 7.2, sub, "small", anchor="start"),
        '</g>',
    ]
b += [f'<path d="M 5 32 L 165 32" fill="none" stroke="{NAVY}" stroke-width="0.25"/>']
write_svg("fig2_taxonomy.svg", 58, "\n".join(b))

# Figure 3: evaluation splits. A ruled line with end caps replaces the
# orientation-sensitive brace decoration.
b = [
    '<g id="evaluation-splits">',
]
splits = [
    (5, "Random cell split", "little biological transfer"),
    (47, "Held-out perturbation", "new interventions"),
    (89, "Held-out context", "cross-cell transfer"),
    (131, "Held-out assay/study", "technical transfer"),
]
for i, (x, title, sub) in enumerate(splits, 1):
    b += [
        f'<g id="split-{i}">',
        box(x, 8, 34, 15, fill=WHITE),
        text(x + 17, 14.0, title, "label"),
        text(x + 17, 18.5, sub, "small muted"),
        '</g>',
    ]
b += [
    '<g id="split-connectors">',
    path("M 39 15.5 L 47 15.5", marker="arrow-teal", stroke=TEAL),
    path("M 81 15.5 L 89 15.5", marker="arrow-teal", stroke=TEAL),
    path("M 123 15.5 L 131 15.5", marker="arrow-teal", stroke=TEAL),
    '</g>',
    '<g id="generalization-scale">',
    f'<path d="M 5 29 L 165 29" fill="none" stroke="{AMBER}" stroke-width="0.55"/>',
    f'<path d="M 5 29 L 5 30.3 M 165 29 L 165 30.3" fill="none" stroke="{AMBER}" stroke-width="0.55"/>',
    text(85, 36.5, "stronger generalization claims", "small muted"),
    '</g>',
    '</g>',
]
write_svg("fig3_splits.svg", 42, "\n".join(b))

print("Wrote fig1_task.svg, fig2_taxonomy.svg, and fig3_splits.svg")
