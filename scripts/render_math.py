#!/usr/bin/env python3
# Copyright (c) ModelScope Contributors. All rights reserved.
"""Render LaTeX-style math (matplotlib mathtext) to a PNG for embedding via .figframe.

Why: hand font / JetBrains Mono lack many math glyphs (nabla, sum, Greek, blackboard
E, sub/superscripts). ASCII math in a codewin looks uneven; mathtext gives paper-grade
symbols. Use for LONG derivations / symbol-heavy formulas; keep short inline formulas
in hand text to preserve the deck's hand-drawn tone.

Usage:
  python3 render_math.py OUT.png "caption||$latex$" "$latex$" ...
  # each arg is either "$latex$" or "caption||$latex$"; lines render top-to-bottom.

Example:
  python3 render_math.py fig.png \\
    "objective||$J(\\theta)=\\sum_{\\tau}P_{\\theta}(\\tau)R(\\tau)$" \\
    "$\\nabla J=\\mathbb{E}[\\nabla\\log P_{\\theta}(\\tau)R(\\tau)]$"

Pitfalls (see references/math-formulas.md):
  * Pass LaTeX as RAW strings (r'...'); '\\nabla' in a normal string becomes newline+abla.
  * matplotlib default fontset has no CJK: keep captions English (or load a CJK font),
    else captions render as tofu boxes.
  * Embed with <div class="figframe blend"><img ...></div> so white bg melts into paper.
"""
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

matplotlib.rcParams['mathtext.fontset'] = 'dejavusans'
SURFACE = '#fcfcfb'
INK = '#0b0b0b'
MUTED = '#52514e'
ACCENT = '#b5482a'


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    out = sys.argv[1]
    lines = []
    for arg in sys.argv[2:]:
        if '||' in arg:
            cap, eq = arg.split('||', 1)
        else:
            cap, eq = '', arg
        lines.append((cap, eq))
    n = len(lines)
    fig = plt.figure(figsize=(11, max(2.6, 0.85 * n + 1.0)))
    fig.patch.set_facecolor(SURFACE)
    y = 1.0 - 0.9 / (n + 1)
    step = 0.9 / (n + 1)
    for cap, eq in lines:
        if cap:
            fig.text(0.03, y, cap, fontsize=11, color=MUTED, va='center')
        fig.text(0.30 if cap else 0.05, y, eq, fontsize=17, color=INK, va='center')
        y -= step
    fig.savefig(out, dpi=200, facecolor=SURFACE)
    plt.close(fig)
    print(f'wrote {out} ({n} lines)')


if __name__ == '__main__':
    main()