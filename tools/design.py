"""Inject the managed font block (top) and design-system block (bottom) into styles.css."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
# works from the build folder (tools/ next to Portfolio/) and from Portfolio/tools/
CSS = next(p for p in (os.path.join(HERE, "..", "styles.css"), os.path.join(HERE, "..", "Portfolio", "styles.css")) if os.path.exists(p))
FIG1 = os.path.join(HERE, "..", "gen", "fig1.css")   # optional: Fig. 1 needs no CSS keyframes any more

LATIN = "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"
LATIN_EXT = "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C0,U+2113,U+2C60-2C7F,U+A720-A7FF"
GREEK = "U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF"

def face(fam, file, weight, style, rng):
    return (f"@font-face {{ font-family: '{fam}'; src: url('assets/fonts/{file}') format('woff2'); "
            f"font-weight: {weight}; font-style: {style}; font-display: swap; unicode-range: {rng}; }}")

faces = []
for w, st in (("500", "normal"), ("600", "normal"), ("500", "italic")):
    faces.append(face("Cormorant Garamond", f"cormorant-garamond-latin-{w}-{st}.woff2", w, st, LATIN))
    faces.append(face("Cormorant Garamond", f"cormorant-garamond-latin-ext-{w}-{st}.woff2", w, st, LATIN_EXT))
for st in ("normal", "italic"):
    faces.append(face("Newsreader", f"newsreader-latin-wght-{st}.woff2", "200 800", st, LATIN))
    faces.append(face("Newsreader", f"newsreader-latin-ext-wght-{st}.woff2", "200 800", st, LATIN_EXT))
for w in ("400", "500"):
    faces.append(face("IBM Plex Mono", f"ibm-plex-mono-latin-{w}-normal.woff2", w, "normal", LATIN))
    faces.append(face("IBM Plex Mono", f"ibm-plex-mono-latin-ext-{w}-normal.woff2", w, "normal", LATIN_EXT))
for st in ("normal", "italic"):
    faces.append(face("STIX Two Text", f"stix-two-text-latin-400-{st}.woff2", "400", st, LATIN))
    faces.append(face("STIX Two Text", f"stix-two-text-latin-ext-400-{st}.woff2", "400", st, LATIN_EXT))
    faces.append(face("STIX Two Text", f"stix-two-text-greek-400-{st}.woff2", "400", st, GREEK))

faces.append("@font-face { font-family: 'STIX Two Math'; src: url('assets/fonts/stix-two-math-subset.woff2') format('woff2'); font-weight: 400; font-style: normal; font-display: swap; }")
FONTS = ("/* ===== FONTS (managed; self-hosted, SIL OFL — no third-party requests) ===== */\n"
         + "\n".join(faces) + "\n/* ===== END FONTS ===== */\n")

DESIGN = r"""
/* ===== DESIGN SYSTEM v4 (managed) ===== */
:root {
  --display: 'Cormorant Garamond', 'Cormorant', 'Iowan Old Style', Georgia, serif;
  --text: 'Newsreader', 'STIX Two Text', 'Iowan Old Style', Georgia, serif;
  --mono: 'IBM Plex Mono', ui-monospace, 'SFMono-Regular', Menlo, monospace;
  --math: 'STIX Two Text', 'Newsreader', 'Times New Roman', serif;
  --serif: var(--text);
  --ivory: #efedea;
  --gold: #e69f00;
  --flux: #b3d6f2;
}
body { font-family: var(--text); font-optical-sizing: auto; text-rendering: optimizeLegibility; -webkit-font-smoothing: antialiased; -moz-osx-font-smoothing: grayscale; font-kerning: normal; }

/* display: headlines and titles */
.hero h1, .eyebrow strong, .wordmark-text, .diagram-header h3, .section-heading h2, .profile-card h3, .project h3,
.dialog-copy h2, .profile-detail h2, .explore-inner h2, .explore-card h3, .area-copy h2, .contact-dialog .contact-card h2,
.contact-card h2, .direction h2, .detail-panel h3, .footer-grid strong, .area-group h3 {
  font-family: var(--display); font-weight: 500; font-feature-settings: "kern", "liga", "dlig" 0;
}
.hero h1 em, .explore-card h3 em { font-family: var(--display); font-style: italic; font-weight: 500; }

/* instrument labels: mono, tracked uppercase */
.kicker, .diagram-eyebrow, .profile-card-index, .project-meta, .detail-panel > span, .capability-list article > span,
.contact-meta, .view-bar-current, .explore-index, .area-group-label, .map-core span, .map-node span,
.profile-card-link, .explore-link, .project-facts dt, .tags span, .site-nav a, .button, .availability {
  font-family: var(--mono); font-weight: 400; font-style: normal;
}
.kicker, .diagram-eyebrow, .profile-card-index, .project-meta, .area-group-label, .explore-index, .view-bar-current,
.map-core span, .map-node span, .project-facts dt, .contact-meta { letter-spacing: 0.14em; text-transform: uppercase; }

/* MathML: journal-grade typesetting with the self-hosted STIX Two Math subset */
math { font-family: 'STIX Two Math', math; font-size: 1.04em; }
.f1-ham math { font-size: 1.08em; }
.f1-legend math { font-size: 1.04em; }
.diagram-formula math { font-size: 1.04em; }
/* math in diagrams and formulas */
.diagram-formula, .holography-caption, .sch-text, .sch-text-soft, .sch-text-small, .sch-text-id, .sch-label,
.sch-label-small, .f1 text { font-family: var(--math); }
.sch-text-label, .sch-ring-label { font-family: var(--mono); letter-spacing: 0.16em; }

/* ---------- Fig. 1: real-time dynamics on the C2 patch (driven by assets/js/fig1.js) ---------- */
.flux-c2 { margin: 12px 0 0; container-type: inline-size; }
.f1 { display: block; width: 100%; height: auto; overflow: visible; -webkit-user-select: none; user-select: none; }
.f1 text { font-family: var(--math); }
.f1-sub { font-size: 72%; }
/* readout */
.f1-panel { fill: rgba(239, 243, 247, 0.022); stroke: rgba(236, 239, 244, 0.13); stroke-width: 0.6; }
.f1-ro-h { fill: rgba(144, 196, 236, 0.8); font-family: var(--mono) !important; font-size: 6.6px; letter-spacing: 0.18em; }
.f1-ro-hs { fill: rgba(239, 243, 247, 0.38); font-family: var(--mono) !important; font-size: 6.2px; letter-spacing: 0.14em; }
.f1-ro-k { fill: rgba(239, 243, 247, 0.74); font-size: 10.5px; font-style: italic; }
.f1-ro-v { fill: #f2f4f7; font-family: var(--mono) !important; font-size: 9px; letter-spacing: 0.04em; }
.f1-ro-c { fill: rgba(239, 243, 247, 0.46); font-family: var(--mono) !important; font-size: 6.6px; letter-spacing: 0.16em; text-transform: uppercase; }
.f1-ro-b { fill: var(--flux); font-size: 10.5px; font-style: italic; }
/* lattice */
.f1-link { fill: none; stroke: rgba(189, 218, 242, 0.2); stroke-width: 1; }
.f1-link-flash { fill: none; stroke: rgba(198, 236, 255, 0.6); stroke-width: 1.3; }
.f1-lid { fill: rgba(239, 243, 247, 0.32); font-size: 9.6px; font-style: italic; }
.f1-sub-id { font-style: normal; }
.f1-vid { fill: rgba(239, 243, 247, 0.36); font-family: var(--mono) !important; font-size: 7.6px; letter-spacing: 0.04em; }
.f1-str { fill: none; stroke: var(--flux); stroke-width: 2.4; stroke-linecap: round; }
.f1-str-glow { fill: none; stroke: rgba(144, 196, 236, 0.6); stroke-width: 9; stroke-linecap: round; filter: url(#f1-glow); }
.f1-burst { fill: url(#f1-burst-g); pointer-events: none; }
.f1-qflash { fill: url(#f1-flash-g); pointer-events: none; }
.f1-r { fill: var(--flux); }
.f1-r-vac { fill-opacity: 0.42; }
.f1-site { fill: #0b1620; stroke: rgba(235, 232, 226, 0.78); stroke-width: 1; }
.f1-q { fill: var(--ivory); }
.f1-q-static { fill-opacity: 0.5; }
.f1-src { fill: none; stroke: rgba(239, 237, 234, 0.72); stroke-width: 0.9; stroke-dasharray: 2.2 2.3; }
.f1-srcl { fill: #f1ede6; font-size: 15px; font-style: italic; }
.f1-srcq { fill: rgba(239, 237, 234, 0.62); font-size: 10px; font-style: italic; }
.f1-ch { fill: #f9f6f1; font-size: 13px; font-style: italic; }
/* closed loop: gauge sector */
.f1-loop-fill { fill: rgba(230, 159, 0, 0.045); }
.f1-loop-ring { fill: none; stroke: var(--gold); stroke-width: 2.1; stroke-linejoin: round; stroke-linecap: round; }
.f1-loop-glow { fill: none; stroke: rgba(230, 159, 0, 0.5); stroke-width: 8.5; stroke-linejoin: round; filter: url(#f1-glow); }
.f1-loop-glint { fill: none; stroke: #fbf4e8; stroke-width: 2.6; stroke-linecap: round; stroke-dasharray: 0.07 0.93; }
.f1-plaq-t { fill: var(--gold); font-size: 13.5px; font-style: italic; }
.f1-plaq-c { fill: rgba(230, 159, 0, 0.72); font-family: var(--mono) !important; font-size: 6.4px; letter-spacing: 0.16em; text-transform: uppercase; }
/* time axis */
.f1-mustar { fill: none; stroke: rgba(239, 237, 234, 0.34); stroke-width: 0.8; stroke-dasharray: 2 2.6; }
.f1-mustar-t { fill: rgba(239, 237, 234, 0.55); font-size: 8.8px; font-style: italic; }
.f1-trace-dim { fill: none; stroke: rgba(239, 237, 234, 0.2); stroke-width: 1.1; stroke-linejoin: round; }
.f1-trace { fill: none; stroke: #f1ede6; stroke-width: 1.35; stroke-linejoin: round; }
.f1-tl-num { fill: rgba(239, 243, 247, 0.55); font-family: var(--mono) !important; font-size: 8px; }
.f1-tl-mu { fill: rgba(239, 243, 247, 0.78); font-size: 12.5px; font-style: italic; }
.f1-ax-dim { stroke: rgba(239, 243, 247, 0.18); stroke-width: 1.2; }
.f1-ax { stroke: var(--flux); stroke-width: 1.6; stroke-linecap: round; }
.f1-ax-brk { stroke: rgba(239, 243, 247, 0.45); stroke-width: 0.9; }
.f1-tick { stroke: rgba(239, 243, 247, 0.34); stroke-width: 0.8; }
.f1-anchor { fill: rgba(239, 237, 234, 0.62); }
.f1-capw { fill: rgba(239, 243, 247, 0.62); }
.f1-cap { font-family: var(--mono); font-size: 7.4px; letter-spacing: 0.16em; }
.f1-cap-m { font-size: 9.6px; font-style: italic; fill: rgba(239, 243, 247, 0.78); }
.f1-cap2 { fill: rgba(239, 243, 247, 0.52); font-size: 8.8px; font-style: italic; }
.f1-ph-line { stroke: rgba(239, 237, 234, 0.45); stroke-width: 0.7; stroke-dasharray: 1.4 1.8; }
.f1-ph-dot { fill: #f9f6f1; }
.f1-ph-ring { fill: #0b1620; stroke: var(--flux); stroke-width: 1.3; }
.f1-ph-core { fill: var(--flux); }
.f1-ph-halo { fill: none; stroke: rgba(179, 214, 242, 0.4); stroke-width: 0.8; transform-box: fill-box; transform-origin: center;
  animation: f1-halo 2.4s ease-out infinite; }
@keyframes f1-halo { 0% { opacity: 0.9; transform: scale(0.65); } 100% { opacity: 0; transform: scale(1.55); } }
.f1.is-dragging .f1-ph-halo, .f1.is-paused .f1-ph-halo { animation: none; opacity: 0; }
.f1-hit { fill: transparent; cursor: ew-resize; touch-action: pan-y; pointer-events: all; }
.f1.is-dragging .f1-hit { cursor: grabbing; }
.f1-ctrl { outline: none; }
.f1-play { cursor: pointer; }
.f1-play-ring { fill: rgba(179, 214, 242, 0.06); stroke: rgba(179, 214, 242, 0.55); stroke-width: 0.9; transition: fill 160ms ease; }
.f1-play:hover .f1-play-ring { fill: rgba(179, 214, 242, 0.16); }
.f1-ic-pause rect, .f1-ic-play { fill: var(--flux); }
.f1-ic-play { display: none; }
.f1.is-paused .f1-ic-play { display: inline; }
.f1.is-paused .f1-ic-pause { display: none; }
.f1-ctrl:focus-visible .f1-play-ring { stroke: #fff; stroke-width: 1.5; }
.f1-slider:focus-visible ~ .f1-ph .f1-ph-ring, .f1-tl:focus-within .f1-ph-ring { stroke-width: 1.8; }
html:not(.js) .f1-play, html:not(.js) .f1-hit { display: none; }

/* the copy stays pinned while the plates scroll, where the screen is tall enough to show all of it */

/* figure plates: a quiet frame with gold registration corners */
@media (min-width: 821px) {
  .hero-theory-visual .theory-panel { position: relative; margin: 0 !important; padding: 18px 22px 16px !important;
    border: 1px solid rgba(239, 237, 234, 0.075) !important;
    background: linear-gradient(180deg, rgba(14, 24, 33, 0.74), rgba(11, 22, 32, 0.52)); }
  .hero-theory-visual .theory-panel + .theory-panel { margin-top: 18px !important; }
  .hero-theory-visual .theory-panel::before { --c: rgba(230, 159, 0, 0.6); position: absolute; inset: -1px; pointer-events: none; content: "";
    background:
      linear-gradient(var(--c), var(--c)) left top / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) left top / 1px 13px no-repeat,
      linear-gradient(var(--c), var(--c)) right top / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) right top / 1px 13px no-repeat,
      linear-gradient(var(--c), var(--c)) left bottom / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) left bottom / 1px 13px no-repeat,
      linear-gradient(var(--c), var(--c)) right bottom / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) right bottom / 1px 13px no-repeat; }
  .flux-block .diagram-header { padding-bottom: 10px; margin-bottom: 4px; border-bottom: 1px solid rgba(239, 237, 234, 0.06); }
  .flux-block .diagram-header::after { margin-left: auto; color: rgba(179, 214, 242, 0.62); content: "INTERACTIVE · DRAG t";
    font-family: var(--mono); font-size: 0.56rem; letter-spacing: 0.18em; text-transform: none; white-space: nowrap; }
  .holography-panel .diagram-header { padding-bottom: 10px; border-bottom: 1px solid rgba(239, 237, 234, 0.06); }
  .flux-c2 { margin-top: 10px; }
}
/* v4: hand-inserted sources, vacuum bonds, glueball loops */
.f1-ins { fill: none; stroke: rgba(241, 237, 230, 0.9); stroke-width: 1.1; stroke-dasharray: 3 2.4; pointer-events: none; }
.f1-vacband { fill: rgba(239, 243, 247, 0.02); stroke: rgba(239, 243, 247, 0.08); stroke-width: 0.5; stroke-dasharray: 1.4 1.8; }
.f1-vact { fill: rgba(239, 243, 247, 0.42); font-size: 6.6px; font-style: italic; }
.f1-hand { fill: rgba(241, 237, 230, 0.78); }
.f1-handt { fill: rgba(241, 237, 230, 0.66); font-family: var(--mono) !important; font-size: 6.4px; letter-spacing: 0.03em; }
.f1-bondglow { opacity: 0.32; }
.f1-lg-tube { stroke: var(--flux); stroke-width: 3; stroke-linecap: round; }
/* v5: colour-singlet clusters, in the notation of Halimeh et al., PRX Quantum 5, 030358 (2024) */
.f1-tri { fill: rgba(223, 227, 231, 0.05); stroke: rgba(223, 227, 231, 0.2); stroke-width: 0.75; stroke-linejoin: round; }
.f1-lk { fill: none; stroke: rgba(223, 227, 231, 0.36); stroke-width: 0.9; }
.f1-ak { fill: none; stroke-width: 1.5; stroke-linecap: round; }
.f1-ak-t { stroke: var(--flux); }
.f1-ak-g { stroke: var(--gold); }
.f1-kg path { fill: none; stroke-linecap: round; }
.f1-kg1 { stroke: rgba(144, 196, 236, 0.11); stroke-width: 13; }
.f1-kg2 { stroke: rgba(144, 196, 236, 0.2); stroke-width: 6; }
.f1-lb path { fill: none; stroke-linecap: round; }
.f1-lo { stroke-width: 15; stroke-opacity: 0.08; }
.f1-lm { stroke-width: 9.4; stroke-opacity: 0.42; }
.f1-lc { stroke-width: 3.6; stroke-opacity: 0.4; }
.f1-lb-t path { stroke: #a9deff; } .f1-lb-t .f1-lc { stroke: #f7fbff; }
.f1-lb-g path { stroke: #e69f00; } .f1-lb-g .f1-lc { stroke: #fbf4e9; }
.f1-lb-i path { stroke: #efedea; } .f1-lb-i .f1-lm { stroke-opacity: 0.3; } .f1-lb-i .f1-lc { stroke: #ffffff; stroke-opacity: 0.32; }
.f1-sr { fill: #0b1620; stroke: rgba(235, 232, 226, 0.66); stroke-width: 0.85; }
.f1-sf { fill: #f1eee9; }
.f1-sh { fill: rgba(239, 237, 234, 0.06); stroke: rgba(239, 237, 234, 0.34); stroke-width: 0.8; }
.f1-mv { pointer-events: none; }
.f1-mv-h { fill: rgba(241, 237, 230, 0.2); }
.f1-mv-c { fill: #fdfaf6; }
.f1-srcs { fill: #f1ede6; stroke: #0b1620; stroke-width: 0.8; }
.f1-rg path { fill: none; stroke-linejoin: round; }
.f1-rg-g1 { stroke: rgba(230, 159, 0, 0.07); stroke-width: 17; }
.f1-rg-g2 { stroke: rgba(230, 159, 0, 0.13); stroke-width: 7.5; }
.f1-g { pointer-events: none; }
.f1-g-h { fill: rgba(179, 214, 242, 0.16); }
.f1-g-c { fill: #fbfdff; }
.f1-g-o { fill: #0b1620; stroke: #fbfdff; stroke-width: 1.15; }
.f1-ghalo { fill: none; stroke: rgba(179, 214, 242, 0.85); stroke-width: 0.9; stroke-dasharray: 2.2 2.4; }
.f1-gs { fill: rgba(239, 243, 247, 0.55); font-family: var(--mono) !important; font-size: 5.6px; letter-spacing: 0.12em; }
.f1-gs-l { fill: none; stroke: rgba(239, 243, 247, 0.28); stroke-width: 0.6; stroke-dasharray: 1 1.6; }
.f1-plaq-s { fill: rgba(230, 159, 0, 0.58); font-size: 7.2px; font-style: italic; }
.f1-link-iflash { fill: none; stroke: rgba(241, 237, 230, 0.75); stroke-width: 1.4; }
.f1-co-l { fill: none; stroke: rgba(179, 214, 242, 0.42); stroke-width: 0.6; }
.f1-co-t { fill: rgba(179, 214, 242, 0.84); font-family: var(--mono) !important; font-size: 6.2px; letter-spacing: 0.16em; }
.f1-co-s { fill: rgba(179, 214, 242, 0.6); font-size: 7.4px; font-style: italic; }
.f1-co-m { display: none; }
/* v7: the figure is a stack of four svg layers with one viewBox -- glow underlay, tube glow (its opacity follows
   P_conn on the compositor), the interactive figure, and the annotations: colour-singlet outlines, glueball markers,
   captions.  Each layer is its own compositor layer, so what changes in one never repaints the others. */
.f1-stage { position: relative; }
.f1-stage > svg.f1 { position: relative; }
.f1-layer { position: absolute; top: 0; left: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none;
  -webkit-user-select: none; user-select: none; will-change: transform; }
.f1-tglow { will-change: transform, opacity; }
.f1-layer text { font-family: var(--math); }
.f1-ol path, .f1-gc circle { fill: none; stroke-linejoin: round; }
.f1-ol-g { stroke: rgba(179, 214, 242, 0.075); stroke-width: 4.6; }
.f1-ol-p { stroke: rgba(179, 214, 242, 0.82); stroke-width: 0.85; stroke-linecap: round; stroke-dasharray: 3.3 2.5; }
.f1-gc-g { stroke: rgba(230, 159, 0, 0.075); stroke-width: 4.6; }
.f1-gc-c { stroke: rgba(230, 159, 0, 0.85); stroke-width: 0.85; stroke-linecap: round; stroke-dasharray: 3.3 2.5; }
.f1-co-dot { fill: rgba(179, 214, 242, 0.8); }
.f1-labels text { paint-order: stroke; stroke: rgba(12, 20, 26, 0.92); stroke-width: 3.2px; stroke-linejoin: round; }
.f1-tl-hex { fill: none; stroke: rgba(230, 159, 0, 0.62); stroke-width: 0.8; stroke-linejoin: round; }
.f1-lg-tri { fill: rgba(223, 227, 231, 0.08); stroke: rgba(223, 227, 231, 0.42); stroke-width: 1; stroke-linejoin: round; }
.f1-lg-s { fill: #0b1620; stroke: rgba(235, 232, 226, 0.75); stroke-width: 0.9; }
.f1-lg-s1 { fill: #f1eee9; }
.f1-lg-lobe { fill: none; stroke: #a9deff; stroke-opacity: 0.45; stroke-width: 6.6; stroke-linecap: round; }
.f1-lg-lobec { fill: none; stroke: #f7fbff; stroke-opacity: 0.4; stroke-width: 2.4; stroke-linecap: round; }
.f1-lg-closedc { fill: none; stroke: rgba(230, 159, 0, 0.35); stroke-width: 5.4; stroke-linejoin: round; }
.f1-legend svg.f1-lg-v { width: 1.2em; height: 1.05em; }
.f1-note { margin: 0.9cqi 0 0; color: rgba(239, 243, 247, 0.4); font-family: var(--text); font-size: clamp(7.5px, 1.45cqi, 10.5px); font-style: italic; text-align: right; }
.f1-note b { font-weight: 600; font-style: normal; }
.f1-caption { margin-top: 1.3cqi; color: rgba(239, 243, 247, 0.46); font-size: clamp(7.5px, 1.4cqi, 10.2px); line-height: 1.5; text-align: left; }
.f1-caption b { color: rgba(239, 243, 247, 0.68); font-weight: 500; }
.f1-caption sub { font-size: 0.75em; line-height: 0; }
/* v3: live readout, exact class bands, magnetic-term inset */
.f1-ro-vc { fill: var(--flux); }
.f1-ro-vf { fill: #f1ede6; }
.f1-ro-u { fill: rgba(239, 243, 247, 0.42); font-family: var(--mono) !important; font-size: 6.6px; letter-spacing: 0.06em; }
.f1-cls-dim .f1-bc { fill: rgba(179, 214, 242, 0.1); }
.f1-cls-dim .f1-b1 { fill: rgba(239, 237, 234, 0.07); }
.f1-cls-dim .f1-b2 { fill: rgba(239, 237, 234, 0.045); }
.f1-cls-dim .f1-b0 { fill: rgba(178, 187, 196, 0.03); }
.f1-cls-lit .f1-bc { fill: rgba(179, 214, 242, 0.4); }
.f1-cls-lit .f1-b1 { fill: rgba(239, 237, 234, 0.3); }
.f1-cls-lit .f1-b2 { fill: rgba(239, 237, 234, 0.15); }
.f1-cls-lit .f1-b0 { fill: rgba(178, 187, 196, 0.08); }
.f1-blc, .f1-bl1, .f1-bl2 { fill: none; stroke-linejoin: round; }
.f1-cls-dim .f1-blc { stroke: rgba(179, 214, 242, 0.28); stroke-width: 0.7; }
.f1-cls-dim .f1-bl1, .f1-cls-dim .f1-bl2 { stroke: rgba(239, 237, 234, 0.14); stroke-width: 0.5; }
.f1-cls-lit .f1-blc { stroke: var(--flux); stroke-width: 1.15; }
.f1-cls-lit .f1-bl1 { stroke: rgba(241, 237, 230, 0.7); stroke-width: 0.7; }
.f1-cls-lit .f1-bl2 { stroke: rgba(241, 237, 230, 0.35); stroke-width: 0.5; }
.f1-pframe { fill: none; stroke: rgba(239, 243, 247, 0.14); stroke-width: 0.6; stroke-dasharray: 1.2 2; }
.f1-bt { font-size: 7.6px; font-style: italic; pointer-events: none; }
.f1-bt-c { fill: #f6faff; }
.f1-bt-f { fill: #f9f6f1; }
.f1-bt-s { fill: rgba(249, 246, 241, 0.72); font-size: 6.2px; }
.f1-ph-pdot { fill: var(--flux); stroke: #0b1620; stroke-width: 0.8; }
.f1-plaq-c2 { fill: rgba(230, 159, 0, 0.62); font-size: 7.4px; font-style: italic; }
.f1-kin-h { fill: var(--gold); font-family: var(--mono) !important; font-size: 6.6px; letter-spacing: 0.18em; }
.f1-kin-hm { fill: var(--gold); font-size: 9px; font-style: italic; }
.f1-kin-s { fill: rgba(239, 243, 247, 0.52); font-size: 7.6px; font-style: italic; }
.f1-kin-ax { fill: none; stroke: rgba(239, 243, 247, 0.28); stroke-width: 0.6; }
.f1-kin-half { fill: none; stroke: rgba(239, 243, 247, 0.14); stroke-width: 0.5; stroke-dasharray: 1 1.8; }
.f1-kin-n { fill: rgba(239, 243, 247, 0.48); font-family: var(--mono) !important; font-size: 6.2px; }
.f1-kin-m { fill: rgba(239, 243, 247, 0.55); font-size: 7.6px; font-style: italic; }
.f1-kin-k0 { fill: none; stroke: var(--flux); stroke-width: 1; stroke-linejoin: round; }
.f1-kin-k0-d { fill: var(--flux); }
.f1-kin-k2 { fill: none; stroke: var(--gold); stroke-width: 1; stroke-linejoin: round; }
.f1-kin-k2-d.is-e { fill: var(--gold); }
.f1-kin-k2-d.is-p { fill: #0b1620; stroke: var(--gold); stroke-width: 0.9; }
.f1-kin-k4 { fill: none; stroke: rgba(230, 159, 0, 0.55); stroke-width: 0.8; stroke-dasharray: 2 1.6; }
.f1-kin-k0.is-switch, .f1-kin-k2.is-switch { stroke-dasharray: 1.6 1.6; opacity: 0.8; }
.f1-kin-k4-d { fill: #0b1620; stroke: rgba(230, 159, 0, 0.6); stroke-width: 0.8; }
.f1-kin-l { font-size: 7.4px; font-style: italic; }
.f1-kin-l0 { fill: var(--flux); }
.f1-kin-l2 { fill: var(--gold); }
.f1-kin-l4 { fill: rgba(230, 159, 0, 0.7); }
.f1-kin-mk { fill: none; stroke: rgba(241, 237, 230, 0.6); stroke-width: 0.7; stroke-dasharray: 1.2 1.6; }
.f1-kin-t { fill: rgba(239, 243, 247, 0.5); font-size: 7px; font-style: italic; }

.f1-ham { display: flex; align-items: flex-start; justify-content: space-between; gap: 0.5em; margin: 1.6cqi 0 0;
  padding-top: 1.6cqi; border-top: 1px solid rgba(236, 239, 244, 0.09); color: #eceff2; font-family: var(--math);
  font-size: clamp(8.5px, 2.12cqi, 14px); line-height: 1.2; white-space: nowrap; }
.f1-ham-h { padding-right: 0.1em; }
.f1-term, .f1-ham-h { display: grid; grid-template-rows: 2.15em auto; justify-items: center; align-items: center; }
.f1-term small { margin-top: 0.55em; padding-top: 0.4em; border-top: 1px solid currentColor; font-family: var(--mono);
  font-size: 0.5em; letter-spacing: 0.16em; text-transform: uppercase; opacity: 0.62; }
.f1-term-m { color: var(--ivory); }
.f1-term-e { color: var(--flux); }
.f1-term-b { color: var(--gold); }
.f1-term-c { color: rgba(239, 243, 247, 0.45); }
.f1-legend { display: flex; flex-wrap: nowrap; justify-content: space-between; gap: 0.8em; margin: 1.5cqi 0 0; padding: 1.5cqi 0 0; border-top: 1px solid rgba(236, 239, 244, 0.09);
  list-style: none; color: rgba(239, 243, 247, 0.56); font-family: var(--text); font-size: clamp(8px, 1.7cqi, 12px); white-space: nowrap; }
.f1-legend li { display: flex; align-items: center; gap: 0.45em; }
.f1-legend svg { width: 2.1em; height: 0.95em; flex: none; }
.f1-legend svg.f1-lg-hex { width: 1.15em; height: 1.05em; }
.f1-lg-site { fill: none; stroke: rgba(235, 232, 226, 0.75); stroke-width: 1; }
.f1-lg-q { fill: var(--ivory); }
.f1-lg-r { fill: var(--flux); }
.f1-lg-open { stroke: var(--flux); stroke-width: 2.2; stroke-linecap: round; }
.f1-lg-closed { fill: none; stroke: var(--gold); stroke-width: 2; stroke-linejoin: round; }


/* ---------- Hero, elevated ---------- */
.hero {
  background:
    radial-gradient(110% 80% at 80% 14%, rgba(95, 149, 187, 0.13), transparent 56%),
    radial-gradient(70% 55% at 6% 104%, rgba(230, 159, 0, 0.045), transparent 62%),
    linear-gradient(160deg, #050c0a 0%, #0d141a 54%, #060d0b 100%);
}
.hero::before {
  /* grain: plain alpha at .014 matches the former overlay blend at .075 on this dark ground (mean difference 0.02/255),
     without making every frame re-blend the whole hero backdrop when something beneath it moves */
  position: absolute; inset: 0; z-index: 1; pointer-events: none; content: ""; opacity: 0.014;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .6 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E");
}
.hero::after { opacity: 0.16; }
.lattice-canvas { opacity: 0.38; }

.wordmark { gap: 14px; }
.wordmark-mark { width: 38px; height: 38px; border-color: rgba(239, 237, 234, 0.32); color: var(--ivory);
  font-family: var(--display); font-size: 1.02rem; font-style: italic; font-weight: 600; letter-spacing: 0.03em; }
.wordmark-text { color: #efece7; font-size: 1.16rem; font-weight: 600; letter-spacing: 0.015em; }
.site-nav { gap: 34px; }
.site-nav a { font-size: 0.66rem; letter-spacing: 0.18em; text-transform: uppercase; opacity: 0.74; }
.site-nav .nav-cta { padding: 11px 17px; border-color: rgba(239, 237, 234, 0.28); }
.site-nav .nav-cta:hover, .site-nav .nav-cta:focus-visible { border-color: var(--flux); color: var(--flux); }

.eyebrow { margin-bottom: min(28px, 3.1vh); }
.eyebrow span { background: rgba(239, 237, 234, 0.5); }
.eyebrow strong { color: #f2efeb; font-size: clamp(2.3rem, min(3.9vw, 6.3vh), 3.9rem); letter-spacing: -0.01em; line-height: 0.95; }
.eyebrow small { margin-top: 4px; color: rgba(179, 214, 242, 0.82); font-family: var(--mono); font-size: clamp(0.62rem, 0.74vw, 0.72rem);
  letter-spacing: 0.22em; text-transform: uppercase; }
.hero h1 { color: #f2efeb; font-size: clamp(2.8rem, min(5.25vw, 8.5vh), 5.2rem); letter-spacing: -0.016em; line-height: 0.92; }
.hero h1 em { color: var(--flux); letter-spacing: -0.012em; }
.hero-intro { max-width: 35.5em; margin-top: min(26px, 2.9vh); color: rgba(236, 239, 242, 0.7); font-size: clamp(0.94rem, min(1.1vw, 1.95vh), 1.1rem); line-height: 1.68; }
.hero-actions { gap: 14px; margin-top: min(30px, 3.3vh); }
.button { min-height: 48px; gap: 16px; padding: 14px 22px; font-size: 0.66rem; font-weight: 500; letter-spacing: 0.2em; text-transform: uppercase; }
.button-primary { color: #08121b; background: var(--flux); }
.button-primary:hover, .button-primary:focus-visible { background: #f6faff; }
.button-ghost { border-color: rgba(239, 237, 234, 0.26); }
.button span[aria-hidden] { font-family: var(--text); font-size: 1rem; letter-spacing: 0; }

.hero-status { display: flex; flex-wrap: wrap; align-items: center; gap: 12px; max-width: 36rem; margin: min(28px, 3.1vh) 0 0; padding: 16px 0 0;
  border-top: 1px solid rgba(239, 237, 234, 0.12); color: rgba(236, 239, 242, 0.8); font-size: 0.9rem; line-height: 1.35; }
.hero-status .signal-dot { width: 6px; height: 6px; flex: none; }
.hero-status-k { color: rgba(179, 214, 242, 0.62); font-family: var(--mono); font-size: 0.58rem; letter-spacing: 0.22em; text-transform: uppercase; }
.hero-status-k::after { content: "—"; margin-left: 12px; color: rgba(239, 237, 234, 0.3); }

/* hero: a wide column for the figure plates; the copy stays in view while the plates scroll */
@media (min-width: 821px) {
  :root { --shell: min(1320px, calc(100vw - 80px)); }
  .hero .shell { width: min(1640px, calc(100vw - 96px)); }
  .site-header { padding: 0 max(40px, calc((100vw - 1320px) / 2)); }
  body[data-view="home"] .site-header { padding: 0 max(48px, calc((100vw - 1640px) / 2)); }
  /* hero: copy left-aligned across the full width, availability top-right, figure plates side by side beneath */
  .hero-grid { min-height: 0; align-items: start; padding-top: 88px; padding-bottom: 16px; grid-template-columns: minmax(0, 1fr); gap: 18px; }
  body[data-view="home"] .site-footer { padding: 10px 0; }
  .hero { overflow: clip; min-height: 0; }
  .hero-copy { position: static; translate: none; max-width: none; margin: 0; text-align: left; display: grid; align-items: start;
    grid-template-columns: minmax(0, 1fr) auto; column-gap: 40px; grid-template-areas: "eyebrow status" "title title" "intro intro" "actions actions"; }
  .eyebrow { grid-area: eyebrow; margin-bottom: 14px; justify-content: flex-start; }
  .eyebrow { grid-template-columns: 28px auto auto; align-items: baseline; column-gap: 16px; }
  .eyebrow small { grid-column: auto; margin: 0; }
  .hero-status { grid-area: status; max-width: none; margin: 10px 0 0; padding: 0; border: 0; justify-content: flex-end; justify-self: end; font-size: clamp(0.92rem, 0.8vw, 1.05rem); }
  .hero-status-k { font-size: 0.7rem; }
  .hero-status .signal-dot { width: 7px; height: 7px; }
  .hero h1 { grid-area: title; max-width: none; font-size: clamp(2rem, 2.8vw, 3.3rem); }
  .hero-theory-visual { transform-origin: top center; }
  .hero h1 em { display: inline; }
  .hero-intro { grid-area: intro; max-width: none; margin-top: 10px; font-size: clamp(0.94rem, 0.98vw, 1.08rem); line-height: 1.5; }
  .hero-actions { grid-area: actions; flex-wrap: nowrap; justify-content: flex-start; gap: 12px; max-width: 50rem; margin: 14px 0 0; }
  .hero-actions .button { flex: 1 1 0; min-width: 0; justify-content: space-between; padding: 13px 16px; white-space: nowrap;
    font-size: clamp(0.66rem, 0.52vw, 0.76rem); letter-spacing: 0.16em; }
  .hero-theory-visual { max-width: none; width: 100%; justify-self: stretch; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; align-items: start; }
  .hero-theory-visual .theory-panel + .theory-panel { margin-top: 0 !important; }
  .eyebrow strong { font-size: clamp(2.4rem, 3.4vw, 4rem); }
  .eyebrow small { font-size: clamp(0.74rem, 0.88vw, 1rem); white-space: nowrap; }
}
/* figure plates: one-line headers */
@media (min-width: 821px) {
  .diagram-header { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 12px; margin-bottom: 10px; }
  .diagram-eyebrow { width: auto; margin: 0; padding: 3px 7px 2px; border: 1px solid rgba(239, 237, 234, 0.22); }
  .diagram-context::before { content: none; }
  .diagram-context { margin: 0; font-size: 0.84rem; }
  .holography-panel { margin-top: 14px !important; padding-top: 12px !important; }
  .ads-stage { width: 84%; margin: 0 auto; }
}
/* figure plates */
.diagram-eyebrow { color: rgba(239, 237, 234, 0.78); font-size: 0.6rem; letter-spacing: 0.22em; }
.diagram-eyebrow span { margin: 0 0.35em; color: rgba(179, 214, 242, 0.6); }
.diagram-header h3 { color: #efece7; font-size: clamp(1.4rem, 1.85vw, 1.85rem); letter-spacing: -0.005em; }
.diagram-context { color: rgba(221, 225, 229, 0.62); font-style: italic; }
@media (min-width: 821px) {
  .holography-panel { margin-top: 20px; padding-top: 16px; border-top: 1px solid rgba(239, 237, 234, 0.08); }
}
.ads-stage svg { position: relative; display: block; }
.diagram-formula { color: #eff1f4; }

.js body:not([data-view="home"]) .wordmark-text { color: var(--ink); }

/* narrow figure columns (short laptop screens): keep each figure header on one line */
.hero-theory-visual { container-type: inline-size; }
@media (min-width: 821px) {
  @container (max-width: 500px) {
    .diagram-header { gap: 2px 9px; }
    .diagram-header h3 { font-size: 1.2rem; }
    .diagram-context { font-size: 0.72rem; }
  }
}
/* narrow figure columns: the legend wraps into two rows */
@container (max-width: 520px) {
  .f1-legend { display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); justify-content: start; gap: 0.4em 1.4em; }
}
/* Fig. 1 on narrow screens: declutter the lattice, wrap the Hamiltonian and legend */
@media (max-width: 820px) {
  @container (max-width: 560px) {
    .f1-lid, .f1-vid { display: none; }
    .f1-ch { font-size: 15px; }
    .f1-ro-k { font-size: 11.5px; } .f1-ro-v { font-size: 10px; } .f1-ro-u { display: none; }
    .f1-cap { font-size: 9px; letter-spacing: 0.1em; } .f1-cap-m { font-size: 11px; } .f1-cap2 { font-size: 10.5px; }
    .f1-tl-num { font-size: 10px; } .f1-mustar-t { font-size: 10.5px; } .f1-tl-mu { font-size: 14px; }
    .f1-play { transform-box: fill-box; transform-origin: center; transform: scale(1.7); }
    .f1-ph-ring { r: 5.6; }
    .f1-ham { flex-wrap: wrap; justify-content: flex-start; gap: 0.7em 0.9em; padding-left: 2.1em; font-size: 11.5px; }
    .f1-ham-h { margin-left: -2.1em; }
    .f1-legend { display: grid; grid-template-columns: 1fr 1fr; gap: 0.7em 1em; font-size: 10.5px; white-space: normal; }
    .f1-legend li:first-child { grid-column: 1 / -1; }
    .f1-co-t { font-size: 9.5px; letter-spacing: 0.1em; } .f1-co-d { display: none; } .f1-co-m { display: inline; }
    .f1-plaq-t { font-size: 18px; } .f1-plaq-c { font-size: 9.5px; letter-spacing: 0.1em; } .f1-plaq-s { font-size: 10.5px; }
    .f1-srcq { font-size: 12px; }
    .f1-gs { font-size: 7.5px; }
    .f1-note { font-size: 9.5px; }
  }
}

@media (max-width: 820px) {
  .eyebrow small { letter-spacing: 0.14em; }
  .hero-status { gap: 10px; padding-top: 14px; }
}

/* generated choreography */
__FIG1_KEYFRAMES__

@media (prefers-reduced-motion: reduce) {
  .f1-ph-halo { animation: none; opacity: 0; }
}
/* ---------- v8: every card carries an ink thumbnail of its figure plate ---------- */
.card-fig { position: absolute; right: clamp(26px, 3.2vw, 44px); bottom: clamp(22px, 2.8vw, 38px); display: flex; flex-direction: column;
  align-items: flex-end; gap: 5px; pointer-events: none; }
.card-fig svg { display: block; width: 118px; height: 63px; overflow: visible; opacity: 0.78; transition: opacity 220ms ease, transform 220ms var(--ease); }
.profile-card:hover .card-fig svg, .profile-card:has(.profile-card-link:focus-visible) .card-fig svg, .project:hover .card-fig svg, .project:focus-within .card-fig svg { opacity: 1; transform: translateY(-2px); }
.card-fig-n { color: #7e8790; font-family: var(--mono); font-size: 0.56rem; letter-spacing: 0.2em; text-transform: uppercase; }
.cf-ink { fill: none; stroke: rgba(36, 68, 101, 0.42); stroke-width: 1; stroke-linejoin: round; }
.cf-dash { stroke-dasharray: 2.6 2.2; }
.cf-key { fill: none; stroke: #0b5c94; stroke-width: 2.1; stroke-linecap: round; stroke-linejoin: round; }
.cf-key-l { fill: none; stroke: #0b5c94; stroke-width: 1.2; stroke-dasharray: 3 2.2; }
.cf-lev { stroke: #0b5c94; stroke-width: 1.3; }
.cf-gold { fill: none; stroke: #b26f00; stroke-width: 1.1; stroke-dasharray: 3 2.2; }
.cf-gold-l { fill: none; stroke: #b26f00; stroke-width: 1.1; stroke-dasharray: 3 2.2; }
.cf-dot { fill: #f6f4f0; stroke: #2a4a6c; stroke-width: 1; }
.cf-src { fill: #f6f4f0; stroke: #273a4c; stroke-width: 1.4; }
.cf-core { fill: #f6f4f0; stroke: #0b5c94; stroke-width: 1.2; }
.cf-trk { stroke: #273a4c; stroke-width: 1.3; stroke-dasharray: 3 2; }
.cf-tipk { fill: #0b5c94; }
.project-body, .profile-card { padding-bottom: max(clamp(32px, 4vw, 52px), 104px); }
@media (max-width: 560px) { .card-fig svg { width: 96px; height: 51px; } }
/* an odd last project card spans the full row, so the grid ends without a gap */
.project-list > .project:last-child:nth-child(odd) { grid-column: 1 / -1; }
.project-list > .project:last-child:nth-child(odd) .project-body { min-height: 0; }
/* ---------- v8: Fig. 2 legend in the language of Fig. 1 ---------- */
.ads-legend { justify-content: center; gap: 0.5em 1.4em; margin-top: 1.4cqi; flex-wrap: wrap; }
.ads-lg-plane { fill: rgba(163, 204, 237, 0.06); stroke: rgba(137, 168, 194, 0.75); stroke-width: 1; }
.ads-lg-loop { fill: none; stroke: #def3ff; stroke-width: 1.5; }
.ads-lg-mesh { fill: none; stroke: rgba(170, 208, 238, 0.85); stroke-width: 1.1; }
.ads-lg-back { stroke-opacity: 0.4; stroke-dasharray: 2 2.4; }
.ads-lg-rad { fill: none; stroke: #aac1d4; stroke-width: 1.1; }
.holography-caption .f1-note { text-align: center; }
/* ---------- v8: figure plates (Fig. 3-10) -- the anatomy and vocabulary of Fig. 1 in every dialog ---------- */
.plate { position: relative; margin: 0; padding: 16px 20px 14px; border: 1px solid rgba(239, 237, 234, 0.075);
  background: linear-gradient(180deg, rgba(14, 24, 33, 0.74), rgba(11, 22, 32, 0.52)); container-type: inline-size; }
.plate::before { --c: rgba(230, 159, 0, 0.6); position: absolute; inset: -1px; pointer-events: none; content: "";
  background:
    linear-gradient(var(--c), var(--c)) left top / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) left top / 1px 13px no-repeat,
    linear-gradient(var(--c), var(--c)) right top / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) right top / 1px 13px no-repeat,
    linear-gradient(var(--c), var(--c)) left bottom / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) left bottom / 1px 13px no-repeat,
    linear-gradient(var(--c), var(--c)) right bottom / 13px 1px no-repeat, linear-gradient(var(--c), var(--c)) right bottom / 1px 13px no-repeat; }
.plate .diagram-header { display: flex; flex-wrap: wrap; align-items: baseline; gap: 2px 12px; margin: 0 0 8px; padding-bottom: 10px;
  border-bottom: 1px solid rgba(239, 237, 234, 0.06); }
.plate .diagram-eyebrow { width: auto; margin: 0; padding: 3px 7px 2px; border: 1px solid rgba(239, 237, 234, 0.22); font-size: 0.6rem; }
.plate .diagram-header h3 { margin: 0; font-size: clamp(1.12rem, 1.5vw, 1.42rem); }
.plate .diagram-context { margin: 0; font-size: 0.82rem; }
.plate .diagram-context::before { content: none; }
.plate-stage { position: relative; }
.plate-svg .plate-stage svg { position: static; display: block; width: 100%; height: auto; overflow: visible; }
.plate-legend { display: flex; flex-wrap: wrap; gap: 0.45em 1.25em; margin: 10px 0 0; padding: 10px 0 0; border-top: 1px solid rgba(236, 239, 244, 0.07);
  list-style: none; color: rgba(239, 243, 247, 0.56); font-family: var(--text); font-size: 0.74rem; line-height: 1.2; }
.plate-legend li { display: flex; align-items: center; gap: 0.45em; }
.plate-legend svg { width: 2.1em; height: 0.95em; flex: none; overflow: visible; }
.plate-legend svg.pl-lg-v { width: 1.2em; height: 1.05em; }
.plate-legend svg.pl-lg-sq { width: 1em; height: 1em; }
.plate-legend sub { font-size: 72%; }
.plate-note { margin: 8px 0 0; color: rgba(239, 243, 247, 0.4); font-family: var(--text); font-size: 0.7rem; font-style: italic; line-height: 1.4; text-align: right; }
.plate-note b { font-weight: 600; font-style: normal; }
.plate.schematic { width: 100%; }
.plate.schematic .plate-legend svg { position: static; inset: auto; display: block; width: 2.1em; height: 0.95em; }
.plate.schematic .plate-legend svg.pl-lg-sq { width: 1em; height: 1em; }
.plate.schematic figcaption.sr-only { margin: 0; }
/* drawing vocabulary */
.pl-svg text { font-family: var(--math); }
.pl-t { fill: rgba(240, 242, 245, 0.88); font-size: 11.5px; }
.pl-ts { fill: rgba(239, 243, 247, 0.56); font-size: 9.6px; }
.pl-ti { font-style: italic; }
.pl-big { font-size: 15px; }
.pl-sub { font-size: 72%; }
.pl-cap { fill: rgba(179, 214, 242, 0.86); font-family: var(--mono) !important; font-size: 7px; letter-spacing: 0.16em; }
.pl-caps { fill: rgba(179, 214, 242, 0.6); font-size: 8.4px; font-style: italic; }
.pl-panel { fill: rgba(239, 237, 234, 0.72); font-family: var(--mono) !important; font-size: 7.4px; letter-spacing: 0.06em; }
.pl-lead { fill: none; stroke: rgba(179, 214, 242, 0.42); stroke-width: 0.6; }
.pl-ldot { fill: rgba(179, 214, 242, 0.85); }
.pl-rule { stroke: rgba(236, 239, 244, 0.09); stroke-width: 0.8; }
.pl-ax { fill: none; stroke: rgba(239, 243, 247, 0.34); stroke-width: 0.8; }
.pl-half { fill: none; stroke: rgba(239, 243, 247, 0.18); stroke-width: 0.6; stroke-dasharray: 1.4 2; }
.pl-num-t { fill: rgba(239, 243, 247, 0.5); font-family: var(--mono) !important; font-size: 7px; }
.pl-curve { fill: none; stroke: #90c4ec; stroke-width: 1.4; stroke-linejoin: round; stroke-linecap: round; }
.pl-curve-iv { fill: none; stroke: rgba(241, 237, 230, 0.8); stroke-width: 1.1; stroke-linejoin: round; }
.pl-area { fill: rgba(144, 196, 236, 0.09); }
.pl-tq { fill: #b3d6f2; }
.pl-tiv { fill: rgba(241, 237, 230, 0.88); }
.pl-gc { fill: none; stroke: rgba(230, 159, 0, 0.85); stroke-width: 0.85; stroke-dasharray: 3.3 2.5; stroke-linecap: round; }
.pl-olpath { fill: none; stroke-linejoin: round; pointer-events: none; }
.pl-level { stroke: rgba(144, 196, 236, 0.5); stroke-width: 1; }
.pl-level-d { stroke: #90c4ec; stroke-width: 1.25; }
.pl-tip { fill: #90c4ec; }
.pl-tip-iv { fill: rgba(241, 237, 230, 0.88); }
.pl-arrow { fill: none; stroke: rgba(144, 196, 236, 0.62); stroke-width: 1; }
.pl-arrow-iv { fill: none; stroke: rgba(241, 237, 230, 0.72); stroke-width: 1; }
.pl-num-c, .pl-step-c { fill: #0d151c; stroke: rgba(239, 237, 234, 0.55); stroke-width: 0.75; }
.pl-num { fill: rgba(239, 237, 234, 0.92); font-family: var(--mono) !important; font-size: 6.6px; }
.pl-step-c { stroke: rgba(144, 196, 236, 0.62); }
.pl-step-end { stroke: rgba(230, 159, 0, 0.9); }
.pl-step { fill: #b3d6f2; font-family: var(--mono) !important; font-size: 8px; }
.pl-dotc { fill: #f1eee9; }
.pl-site { fill: #0b1620; stroke: rgba(235, 232, 226, 0.66); stroke-width: 0.85; }
.pl-spin { fill: none; stroke: #f1eee9; stroke-width: 1.2; }
.pl-bond { stroke: rgba(144, 196, 236, 0.78); stroke-linecap: round; }
.pl-bond-s { stroke-width: 2.4; }
.pl-bond-w { stroke-width: 1.1; }
.pl-bond2 { stroke: rgba(223, 227, 231, 0.42); stroke-width: 0.9; stroke-dasharray: 3 2.6; }
.pl-q { fill: #e69f00; font-size: 13px; font-style: italic; }
.pl-box { fill: rgba(14, 27, 38, 0.9); stroke: rgba(236, 239, 244, 0.24); stroke-width: 0.9; }
.pl-box-strong { stroke: rgba(144, 196, 236, 0.5); }
/* Fig. 11: local machine outline, planned (amber) and external (dotted) elements */
.pl-ol { fill: none; stroke: rgba(179, 214, 242, 0.5); stroke-width: 0.9; stroke-dasharray: 3.3 2.5; }
.pl-box-dev { stroke: rgba(230, 159, 0, 0.72); stroke-dasharray: 3.3 2.5; }
.pl-box-ext { stroke: rgba(239, 237, 234, 0.5); stroke-dasharray: 1.4 2.4; }
.pl-dev { fill: none; stroke: rgba(230, 159, 0, 0.8); stroke-width: 1; stroke-dasharray: 3.3 2.5; }
.pl-tip-dev { fill: rgba(230, 159, 0, 0.9); }
.pl-strike { stroke: rgba(239, 237, 234, 0.7); stroke-width: 1; }
.pl-svg .pl-goldt { fill: rgba(230, 159, 0, 0.92); }
.pl-svg .pl-caps.pl-goldt { fill: rgba(230, 159, 0, 0.7); }
.pl-svg .pl-ivt { fill: rgba(239, 237, 234, 0.82); }
.pl-svg .pl-caps.pl-ivt { fill: rgba(239, 237, 234, 0.58); }
.pl-grid { stroke: rgba(144, 196, 236, 0.1); stroke-width: 0.7; }
.pl-track { stroke: rgba(241, 237, 230, 0.9); stroke-width: 1.5; stroke-linecap: round; }
.pl-track-in { stroke-dasharray: 3 2.4; stroke-opacity: 0.6; }
.pl-photon { fill: none; stroke: rgba(239, 243, 247, 0.5); stroke-width: 0.9; stroke-dasharray: 1.6 2.2; stroke-linejoin: round; }
.pl-cathode { stroke: rgba(230, 159, 0, 0.85); stroke-width: 1.6; stroke-linecap: round; }
.pl-signal { fill: none; stroke: rgba(144, 196, 236, 0.66); stroke-width: 1.1; }
.pl-signal-thin { fill: none; stroke: rgba(144, 196, 236, 0.55); stroke-width: 0.9; stroke-linejoin: round; }
.pl-wave { fill: none; stroke: rgba(144, 196, 236, 0.6); stroke-width: 1; }
.pl-halo { fill: rgba(179, 214, 242, 0.16); }
.pl-tri-big { stroke-width: 0.9; }
.pl-labels text, text.pl-hl, .pl-svg .f1-srcl, .pl-svg .f1-srcq { paint-order: stroke; stroke: rgba(12, 20, 26, 0.92); stroke-width: 3.2px; stroke-linejoin: round; }
/* legend icons */
.pl-lg-ol { fill: none; stroke: rgba(179, 214, 242, 0.85); stroke-width: 1.1; stroke-dasharray: 3 2.2; }
.pl-lg-gc { fill: none; stroke: rgba(230, 159, 0, 0.9); stroke-width: 1.1; stroke-dasharray: 3 2.2; }
.pl-lg-curve { fill: none; stroke: #90c4ec; stroke-width: 1.6; }
.pl-lg-curve-iv { fill: none; stroke: rgba(241, 237, 230, 0.85); stroke-width: 1.4; }
.pl-lg-level { stroke: rgba(144, 196, 236, 0.6); stroke-width: 1.3; }
.pl-lg-doublet { stroke: #90c4ec; stroke-width: 1.3; }
.pl-lg-area { fill: rgba(144, 196, 236, 0.18); stroke: #90c4ec; stroke-width: 1; }
.pl-lg-site { fill: #0b1620; stroke: rgba(235, 232, 226, 0.75); stroke-width: 1.2; }
.pl-lg-bond { stroke: rgba(144, 196, 236, 0.85); stroke-width: 2.4; stroke-linecap: round; }
.pl-lg-bond2 { stroke: rgba(223, 227, 231, 0.55); stroke-width: 1.2; stroke-dasharray: 3 2.4; }
.pl-lg-track { stroke: rgba(241, 237, 230, 0.9); stroke-width: 1.8; stroke-linecap: round; }
.pl-lg-photon { stroke: rgba(239, 243, 247, 0.65); stroke-width: 1.2; stroke-dasharray: 1.8 2.2; }
.pl-lg-signal, .pl-lg-flow { fill: none; stroke: rgba(144, 196, 236, 0.8); stroke-width: 1.3; }
.pl-lg-est { stroke: rgba(144, 196, 236, 0.7); stroke-width: 1.2; } .pl-lg-est-d { fill: #90c4ec; }
.pl-lg-dev { stroke: rgba(230, 159, 0, 0.75); stroke-width: 1.1; stroke-dasharray: 3 2.4; } .pl-lg-dev-d { fill: #e69f00; }
.pl-lg-base { stroke: rgba(239, 237, 234, 0.5); stroke-width: 1.1; stroke-dasharray: 1.4 2.4; } .pl-lg-base-d { fill: rgba(239, 237, 234, 0.85); }
/* the profile maps: nodes as annotations, coloured by maturity, on the plate ground */
.plate.schematic .map-core, .plate.schematic .map-node { --cat: rgba(144, 196, 236, 0.7); border: 0; border-top: 1px solid var(--cat);
  background: #0f1b27; box-shadow: 0 0 0 5px #0f1b27; backdrop-filter: none; }
.plate.schematic .map-node { padding: 9px 11px 10px; }
.plate.schematic .map-core { border: 1px solid rgba(144, 196, 236, 0.5); box-shadow: 0 0 0 5px #0f1b27, 0 0 30px rgba(144, 196, 236, 0.1); }
.plate.schematic .map-node span { color: rgba(179, 214, 242, 0.9); }
.plate.schematic .map-dev { --cat: rgba(230, 159, 0, 0.8); }
.plate.schematic .map-dev span { color: #e69f00; }
.plate.schematic .map-base { --cat: rgba(239, 237, 234, 0.55); }
.plate.schematic .map-base span { color: rgba(239, 237, 234, 0.78); }
.plate.schematic .map-core strong, .plate.schematic .map-node strong { color: #f0f3f5; }
.sch-edge-est { stroke: rgba(144, 196, 236, 0.5); stroke-dasharray: none; stroke-width: 1; }
.sch-edge-dev { stroke: rgba(230, 159, 0, 0.55); stroke-dasharray: 3.3 2.5; stroke-width: 0.95; }
.sch-edge-base { stroke: rgba(239, 237, 234, 0.32); stroke-dasharray: 1.4 2.6; stroke-width: 1; }
.sch-ring-est { fill: none; stroke: rgba(179, 214, 242, 0.55); stroke-width: 1; stroke-dasharray: 3.3 2.5; stroke-linecap: round; }
.sch-ring-dev { fill: none; stroke: rgba(230, 159, 0, 0.55); stroke-width: 1; stroke-dasharray: 3.3 2.5; stroke-linecap: round; }
.sch-ring-label-est { fill: rgba(179, 214, 242, 0.7); font-family: var(--mono); font-size: 8px; letter-spacing: 0.22em; }
.sch-ring-label-dev { fill: rgba(230, 159, 0, 0.75); font-family: var(--mono); font-size: 8px; letter-spacing: 0.22em; }
.plate .sch-hex { stroke: rgba(144, 196, 236, 0.075); }
.plate .sch-tip { fill: #90c4ec; }
.plate .sch-tip-gold { fill: #e69f00; }
/* narrow plates: the drawings keep a legible size and scroll sideways */
@container (max-width: 520px) {
  .plate-svg .plate-stage { overflow-x: auto; -webkit-overflow-scrolling: touch; }
  .plate-svg .plate-stage svg { width: 560px; max-width: none; }
  .plate { padding: 12px 12px 10px; }
  .plate-legend { font-size: 0.7rem; gap: 0.4em 1em; }
}
@media (max-width: 820px) { .plate { margin-top: 6px; } }

/* ---- footer meta: update stamp and source link ---- */
.footer-meta { gap: 3px; text-align: center; }
.footer-meta time { color: #dee2e5; }
.footer-grid .footer-meta a { color: #c0c8d1; font-size: inherit; text-decoration: underline; text-decoration-color: rgba(192, 200, 209, 0.45); text-underline-offset: 2px; }
.footer-grid .footer-meta a:hover { color: var(--mint); text-decoration-color: currentColor; }
.dialog-note { margin: 0; color: var(--ink-soft); font-family: var(--text); font-size: 0.9rem; font-style: italic; }
/* ---- Fig. 2: the internal S⁵ turns slowly clockwise ---- */
.ads-svg .ads-s5-spin { transform-box: fill-box; transform-origin: center; }
.ads-svg.ads-playing .ads-s5-spin { animation: ads-spin 14s linear infinite; }
@keyframes ads-spin { to { transform: rotate(360deg); } }
.ads-svg .ads-play { cursor: pointer; outline: none; }
.ads-svg .ads-play-ring { fill: rgba(179, 214, 242, 0.06); stroke: rgba(179, 214, 242, 0.55); stroke-width: 0.9; transition: fill 160ms ease; }
.ads-svg .ads-play:hover .ads-play-ring, .ads-svg .ads-play:focus-visible .ads-play-ring { fill: rgba(179, 214, 242, 0.16); }
.ads-svg .ads-ic-pause rect, .ads-svg .ads-ic-play { fill: #b3d6f2; }
.ads-svg .ads-ic-play { display: none; }
.ads-svg:not(.ads-playing) .ads-ic-play { display: inline; }
.ads-svg:not(.ads-playing) .ads-ic-pause { display: none; }
html:not(.js) .ads-svg .ads-play { display: none; }
.holography-panel .diagram-header::after { margin-left: auto; color: rgba(179, 214, 242, 0.62); content: "ANIMATED · 10 s LOOP";
  font-family: var(--mono); font-size: 0.56rem; letter-spacing: 0.18em; text-transform: none; white-space: nowrap; }

/* language switch (nav) */
.lang-switch { display: inline-flex; align-items: center; gap: 2px; padding: 2px; border: 1px solid rgba(239, 237, 234, 0.14); }
.site-nav .lang-switch a { padding: 5px 8px; font-family: var(--mono); font-size: 0.6rem; letter-spacing: 0.16em; opacity: 0.62; }
.site-nav .lang-switch a::after { display: none; }
.site-nav .lang-switch a:hover, .site-nav .lang-switch a:focus-visible { opacity: 1; }
.site-nav .lang-switch a[aria-current="page"] { color: #08121b; background: var(--flux); opacity: 1; }
@media (max-width: 820px) {
  .site-nav .lang-switch { margin-top: 10px; }
  .site-nav .lang-switch a { font-family: var(--mono); font-size: 0.82rem; letter-spacing: 0.16em; }
  .site-nav .lang-switch a[aria-current="page"] { color: #08121b; }
}
/* legal links (Impressum / privacy): footer on every view, compact line on the home view */
.hero-legal { margin: 0; color: rgba(192, 200, 209, 0.72); font-family: var(--mono); font-size: 0.6rem; letter-spacing: 0.14em; text-transform: uppercase; text-align: center; }
.hero-legal a { color: inherit; text-decoration: none; }
.hero-legal a:hover, .hero-legal a:focus-visible { color: var(--mint); }
.footer-legal { white-space: nowrap; }
@media (min-width: 821px) {
  .hero-grid { position: relative; }
  .hero-legal { position: absolute; right: 0; bottom: 3px; line-height: 1; font-size: 0.56rem; text-align: right; }
}
@media (max-width: 820px) {
  .hero-legal { margin: 18px 0 8px; }
  .footer-grid > div.footer-meta { display: flex; grid-column: 1 / -1; order: 3; align-items: flex-start; text-align: left; }
  .footer-meta > span:not(.footer-legal) { display: none; }
}
/* ---------- Prussian system (Nov 2026): paper, ink, cyanotype; amber = one meaning per figure ---------- */
.hero {
  background:
    radial-gradient(110% 80% at 80% 10%, rgba(144, 196, 236, 0.07), transparent 58%),
    linear-gradient(165deg, #09121b 0%, #0d1923 55%, #0a131c 100%);
}
/* one filled call to action; everything else is quiet */
.button-primary { color: #0b1620; background: var(--mint); }
.button-primary:hover, .button-primary:focus-visible { background: var(--flux); }
.button-ghost { border-color: rgba(239, 243, 247, 0.26); }
.button-ghost:hover, .button-ghost:focus-visible { border-color: var(--mint); color: var(--mint); }
/* the lead paragraph reads as a paragraph, not a banner */
.hero-intro { max-width: 68ch; }
/* the intro of Dec 2026 is longer: on desktop the wider measure keeps it to six or seven lines so the figures below
   keep their size; 82 characters is still within a comfortable reading measure */
@media (min-width: 1024px) { .hero-intro { max-width: 82ch; } }
/* availability is the single warm signal in the chrome */
.hero-status .signal-dot, .signal-dot { background: var(--gold); box-shadow: 0 0 0 4px rgba(230, 159, 0, 0.14); }
/* wordmark: thin cyanotype frame on night, Prussian on paper */
.wordmark-mark { border-color: rgba(144, 196, 236, 0.55); color: var(--mint); background: transparent; }
.js body:not([data-view="home"]) .wordmark-mark { border-color: rgba(0, 78, 129, 0.5); color: #004e81; }
/* language switch: underline, never a filled block */
.site-nav .lang-switch { border-color: rgba(239, 243, 247, 0.16); }
.site-nav .lang-switch a[aria-current="page"] { color: inherit; background: transparent; opacity: 1;
  text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 4px; }
/* figure frames: corner ticks in cyanotype, not amber */
.hero-theory-visual .theory-panel::before, .plate::before { --c: rgba(144, 196, 236, 0.5); }
/* Fig. 1 time-axis bands: cool paper-white instead of warm grey */
.f1-cls-dim .f1-b1 { fill: rgba(214, 226, 238, 0.06); }
.f1-cls-dim .f1-b2 { fill: rgba(214, 226, 238, 0.035); }
.f1-cls-lit .f1-b1 { fill: rgba(214, 226, 238, 0.22); }
.f1-cls-lit .f1-b2 { fill: rgba(214, 226, 238, 0.1); }
.f1-cls-lit .f1-bl1 { stroke: rgba(232, 238, 245, 0.72); }
.f1-cls-lit .f1-bl2 { stroke: rgba(232, 238, 245, 0.36); }
.f1-cls-dim .f1-bl1, .f1-cls-dim .f1-bl2 { stroke: rgba(232, 238, 245, 0.14); }
/* labels that sit on night surfaces use cyanotype, labels on paper use Prussian */
.project-dialog .project-facts dt, .section-dark .text-link, .project-dialog .text-link { color: var(--mint); }
.contact-dialog .kicker, .project-dialog .kicker, .section-dark .kicker { color: var(--mint); }
.project-dialog .area-group-label, .project-dialog .map-core span, .project-dialog .map-node span,
.project-dialog .capability-list article > span, .project-dialog .explore-index, .plate .map-core span, .plate .map-node span { color: var(--mint); }
.project-dialog .sch-text-label, .plate .sch-text-label { fill: var(--mint); }
.page-progress span { background: var(--mint); }
/* ---------- emphasis hierarchy: gold = who you are (highest), blue = structure (medium), neutrals = reading ---------- */
:root { --gold-ink: #956300; }               /* the same amber, deepened to 4.7:1 for paper */
.hero .eyebrow span { display: none; }
.hero .eyebrow { grid-template-columns: minmax(0, auto); }
.hero .eyebrow small { grid-column: auto; }
/* name and degree share one line when there is room; otherwise the degree drops below the name by itself. As a
   two-column grid the name broke into two lines below ~1190px (German: ~1330px) and the degree ran into the
   availability line below ~1040px - half-screen windows, small laptops and tablets held sideways. */
@media (min-width: 821px) {
  .hero .eyebrow { display: flex; flex-wrap: wrap; align-items: baseline; column-gap: 16px; row-gap: 7px; }
  .hero .eyebrow strong, .hero .eyebrow small { flex: none; white-space: nowrap; }
}
.hero .eyebrow small { color: var(--gold); }
.hero h1 em { color: var(--gold); }
.hero-status-k { color: var(--mint); }
.hero-status-k::after { color: rgba(239, 243, 247, 0.34); }
.profile-card-index { color: #004e81; }
.project .project-meta span:first-child { color: #004e81; }
.project:has([data-project="heat"]) .project-meta span:first-child { color: var(--gold-ink); }
.dialog-project .project-meta span:first-child { color: var(--gold); }
.dialog-project[data-key="heat"] .project-meta span:first-child { color: var(--gold); }

/* ---------- hero actions: the two paths in cyanotype, the CV in gold ---------- */
.button-gold { color: #0b1620; border-color: transparent; background: var(--gold); }
.button-gold:hover, .button-gold:focus-visible { color: #0b1620; background: #f2b84b; }
.hero .button-primary + .button-primary { margin-left: 0; }

/* ---------- inner views (profile, projects) on Prussian night; boxes framed in gold ---------- */
.js body:not([data-view="home"]) { background: var(--night); }
.view {
  --paper: #0d1923; --paper-bright: #111e2a; --ink: #edf0f3; --ink-soft: #a4acb6;
  --line: rgba(239, 243, 247, 0.12); --mint-strong: var(--mint); --gold-ink: var(--gold);
  color: var(--ink); background: var(--night);
}
.view-bar { background: var(--night); border-bottom-color: rgba(239, 243, 247, 0.1); }
.view-bar a { color: var(--mint); }
.view-bar-current { color: var(--ink-soft); }
/* header over the inner views */
.js body:not([data-view="home"]) .site-header, .js body:not([data-view="home"]) .site-header.scrolled {
  color: #edf0f3; border-bottom: 1px solid rgba(239, 243, 247, 0.1); background: rgba(13, 25, 35, 0.92); }
.js body:not([data-view="home"]) .wordmark-mark { border-color: rgba(144, 196, 236, 0.55); color: var(--mint); }
.js body:not([data-view="home"]) .wordmark-text { color: #edf0f3; }
.js body:not([data-view="home"]) .site-nav a::after { background: var(--mint); }
.js body:not([data-view="home"]) .site-nav .nav-cta { border-color: rgba(144, 196, 236, 0.5); }
/* text inside the boxes */
.view .profile-card-index { color: var(--mint); }
.view .project .project-meta span:first-child { color: var(--gold); }
.view .project:has([data-project="heat"]) .project-meta span:first-child { color: var(--gold); }
.view .project-meta, .view .card-fig-n { color: var(--ink-soft); }
.view .profile-card-link, .view .project-open { color: var(--mint); }
/* card thumbnails redrawn for night */
.view .cf-ink { stroke: rgba(239, 243, 247, 0.3); }
.view .cf-key, .view .cf-key-l, .view .cf-lev { stroke: var(--mint); }
.view .cf-tipk { fill: var(--mint); }
.view .cf-gold, .view .cf-gold-l { stroke: var(--gold); }
.view .cf-dot { fill: #111e2a; stroke: rgba(239, 243, 247, 0.7); }
.view .cf-src { fill: #111e2a; stroke: #edf0f3; }
.view .cf-core { fill: #111e2a; stroke: var(--mint); }
.view .cf-trk { stroke: rgba(239, 243, 247, 0.55); }
/* every small label reaches WCAG AA (4.5:1) on its own surface */
.profile-card-index, .project-meta, .card-fig-n { color: var(--ink-soft); }
.project-dialog .project-meta { color: rgba(239, 243, 247, 0.62); }
.site-nav .lang-switch a { opacity: 0.8; }
.contact-meta { color: rgba(239, 243, 247, 0.6); }
.dialog-note { color: var(--ink-soft); }
.project-dialog .dialog-note, .contact-dialog .dialog-note { color: rgba(239, 243, 247, 0.62); }
.plate-note, .f1-note { color: rgba(239, 243, 247, 0.58); }
.f1-term small { opacity: 0.95; }
.f1-term-c { color: rgba(239, 243, 247, 0.62); }
/* ================= ATMOSPHERE & GLASS (Nov 2026) =================
   One fixed lighting rig behind every dark page: aurora glows, light shafts from the upper right, film grain.
   Content scrolls over it and the glass cards diffuse it. The rig is static: it only "comes on" once per page load
   (transform and opacity, about three seconds, never under prefers-reduced-motion). Measured in software rendering,
   a continuously moving full-screen light halves the frame rate of the home figures, so nothing here moves while
   the page is at rest, and no blend modes or filters are used on the rig. */
@property --lit { syntax: "<number>"; inherits: true; initial-value: 0; }
@property --hot { syntax: "<number>"; inherits: true; initial-value: 0; }
:root { --r-sm: 6px; --r-md: 10px; --r-lg: 16px; --r-xl: 22px; }
body.night { background: #0a141d; }
.atmosphere { position: fixed; z-index: -1; inset: 0; overflow: hidden; pointer-events: none; contain: strict;
  background: linear-gradient(168deg, #070e16 0%, #0c1722 48%, #09121b 100%); }
.atmosphere span { position: absolute; display: block; }
.atm-aurora { inset: -14%;
  background:
    radial-gradient(34% 38% at 80% 20%, rgba(104, 170, 232, 0.17), transparent 72%),
    radial-gradient(38% 44% at 12% 80%, rgba(0, 98, 172, 0.30), transparent 74%),
    radial-gradient(34% 30% at 56% 100%, rgba(46, 120, 196, 0.16), transparent 72%),
    radial-gradient(16% 18% at 94% 84%, rgba(230, 159, 0, 0.065), transparent 72%);
  animation: atm-rise 2.4s cubic-bezier(0.2, 0.7, 0.2, 1) backwards; }
.atm-beams { inset: -16% -8% -6% -8%; transform-origin: 86% 4%;
  background: __ATM_BEAMS__;
  -webkit-mask-image: radial-gradient(118% 128% at 86% 4%, transparent 0%, #000 9%, rgba(0, 0, 0, 0.72) 32%, rgba(0, 0, 0, 0.3) 58%, transparent 84%);
          mask-image: radial-gradient(118% 128% at 86% 4%, transparent 0%, #000 9%, rgba(0, 0, 0, 0.72) 32%, rgba(0, 0, 0, 0.3) 58%, transparent 84%);
  animation: atm-beams-in 3s cubic-bezier(0.2, 0.7, 0.2, 1) 0.12s backwards; }
.atm-horizon { right: 0; bottom: 0; left: 0; height: 34%; background: linear-gradient(0deg, rgba(4, 9, 15, 0.5), transparent); }
.atm-grain { inset: 0; opacity: 0.03;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='180' height='180'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 1 0 0 0 0 1 0 0 0 0 1 0 0 0 .6 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
@keyframes atm-rise { from { opacity: 0.3; transform: scale(1.07); } }
@keyframes atm-beams-in { from { opacity: 0; transform: rotate(-9deg); } }
@media (max-width: 820px) { .atmosphere { opacity: 0.86; } }
@media (prefers-reduced-motion: reduce) { .atmosphere span { animation: none; } }
/* Print and "save as PDF": the night design is kept as designed (flat, without the lights). Left to the browser's
   default, backgrounds are dropped and the pale text lands on white paper, cards below the fold are still
   transparent (they are only revealed on scroll) and the fixed header is repeated on every sheet. */
@page night { margin: 0; }   /* night pages bleed to the edge; the paper legal pages keep the browser's margins */
@media print {
  /* the page background belongs to the root element, so it needs the setting as well */
  html:has(body.night), body.night { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  body.night { page: night; background: #0b1620; }
  .atmosphere, .page-progress, .skip-link, .lattice-dots { display: none !important; }
  .site-header { position: absolute; -webkit-backdrop-filter: none; backdrop-filter: none; }
  .js .reveal { opacity: 1 !important; transform: none !important; }
  .view .project, .view .profile-card { -webkit-backdrop-filter: none; backdrop-filter: none; background: #111e2a; box-shadow: none; break-inside: avoid; }
  .view .project::after, .view .profile-card::after { display: none; }
}
/* Windows contrast themes: the system colours take over, so the lights go and the foil words become plain text */
@media (forced-colors: active) {
  .atmosphere { display: none; }
  .hero h1 em { background: none; -webkit-text-fill-color: currentColor; filter: none; }
}

/* every dark surface now lets the rig show through */
.hero { background: none; }
.hero::before { display: none; }                 /* the grain lives in the rig */
.view, .view-bar { background: transparent; }
.view { --ink-soft: #b3bac3; }
.view-bar { border-bottom-color: rgba(144, 196, 236, 0.09); }
.site-footer { border-top: 1px solid rgba(144, 196, 236, 0.08); background: linear-gradient(180deg, rgba(6, 12, 19, 0), rgba(6, 12, 19, 0.55)); }
.site-header.scrolled, .js body:not([data-view="home"]) .site-header, .js body:not([data-view="home"]) .site-header.scrolled {
  border-bottom: 1px solid rgba(144, 196, 236, 0.1);
  background: linear-gradient(180deg, rgba(8, 16, 24, 0.86), rgba(8, 16, 24, 0.68));
  -webkit-backdrop-filter: blur(18px) saturate(150%); backdrop-filter: blur(18px) saturate(150%); }
.page-progress span { box-shadow: 0 0 12px rgba(144, 196, 236, 0.55); }
::selection { color: #fff; background: rgba(0, 98, 172, 0.7); }

/* ---------- glass ---------- */
/* a hairline that catches the light: bright at the upper left, nearly gone along the sides, back at the lower right */
.view .project::before, .view .profile-card::before, .plate::before {
  position: absolute; z-index: 1; inset: 0; height: auto; padding: 1px; border-radius: inherit; pointer-events: none; content: "";
  transform: none; transition: none;
  background: linear-gradient(140deg, rgba(196, 224, 246, 0.42), rgba(144, 196, 236, 0.1) 28%, rgba(144, 196, 236, 0.06) 62%, rgba(144, 196, 236, 0.24));
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor;
          mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); }
.plate::before { inset: -1px; }
@media (min-width: 821px) {
  .hero-theory-visual .theory-panel::before {
    inset: -1px; padding: 1px; border-radius: inherit;
    background: linear-gradient(140deg, rgba(196, 224, 246, 0.42), rgba(144, 196, 236, 0.1) 28%, rgba(144, 196, 236, 0.06) 62%, rgba(144, 196, 236, 0.24));
    -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor;
            mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0); }
  /* figure panels on the home view: tinted glass, deliberately without a live backdrop blur. The figures inside
     animate all the time, so a blur would be recomputed on every frame (measured: 59 -> 33 frames a second in
     software rendering). What lies behind is already soft light; the lattice is masked out of this zone instead. */
  .hero-theory-visual .theory-panel {
    border: 1px solid transparent !important; border-radius: var(--r-lg);
    background:
      linear-gradient(128deg, rgba(255, 255, 255, 0.05) 0%, rgba(255, 255, 255, 0) 26%),
      linear-gradient(180deg, rgba(144, 196, 236, 0.05), rgba(144, 196, 236, 0.014)),
      rgba(8, 16, 24, 0.42);
    box-shadow: 0 24px 60px rgba(2, 8, 14, 0.34); }
  /* the lattice belongs to the title corner, opposite the light, and recedes before the panels
     (script.js fades the drifting dots with the same ellipse) */
  .lattice-canvas {
    -webkit-mask-image: radial-gradient(120% 100% at 0% 0%, #000 0%, #000 30%, rgba(0, 0, 0, 0.1) 62%, rgba(0, 0, 0, 0.1) 100%);
            mask-image: radial-gradient(120% 100% at 0% 0%, #000 0%, #000 30%, rgba(0, 0, 0, 0.1) 62%, rgba(0, 0, 0, 0.1) 100%); }
}
/* figure plates inside the dialogs: the same panel, without blur (the dialog behind them is opaque) */
.plate { border-color: transparent; border-radius: var(--r-lg);
  background:
    linear-gradient(128deg, rgba(255, 255, 255, 0.04) 0%, rgba(255, 255, 255, 0) 26%),
    linear-gradient(180deg, rgba(144, 196, 236, 0.05), rgba(144, 196, 236, 0.014)),
    rgba(8, 16, 24, 0.36);
  box-shadow: 0 18px 44px rgba(2, 8, 14, 0.3); }

/* the cards: frosted glass; a gold light follows the pointer along the edge, a pale one across the surface */
.view .project, .view .profile-card {
  isolation: isolate; border: 0; border-radius: var(--r-lg);
  background:
    linear-gradient(128deg, rgba(255, 255, 255, 0.055) 0%, rgba(255, 255, 255, 0) 30%),
    linear-gradient(180deg, rgba(144, 196, 236, 0.06), rgba(144, 196, 236, 0.018)),
    rgba(9, 18, 27, 0.26);
  -webkit-backdrop-filter: blur(18px) saturate(150%); backdrop-filter: blur(18px) saturate(150%);
  box-shadow: 0 20px 50px rgba(2, 8, 14, 0.3);
  transition: opacity 700ms var(--ease), transform 700ms var(--ease), translate 380ms var(--ease), --lit 320ms ease, --hot 320ms ease; }
.view .project::before, .view .profile-card::before {
  background:
    radial-gradient(340px circle at var(--sx, 50%) var(--sy, 0%), rgb(244 184 62 / calc(var(--lit, 0) * 0.95)), rgb(230 159 0 / calc(var(--lit, 0) * 0.3)) 44%, transparent 70%),
    linear-gradient(rgb(230 159 0 / calc(var(--hot, 0) * 0.72)), rgb(230 159 0 / calc(var(--hot, 0) * 0.72))),
    linear-gradient(140deg, rgba(196, 224, 246, 0.42), rgba(144, 196, 236, 0.1) 28%, rgba(144, 196, 236, 0.06) 62%, rgba(144, 196, 236, 0.24)); }
/* the hover state lives on one layer that only fades in: the surface light and the deeper shadow. Fading a layer is
   done by the compositor; animating box-shadow itself would re-rasterise a 76px blur on every frame. */
.view .project::after, .view .profile-card::after {
  position: absolute; z-index: -1; inset: 0; border-radius: inherit; pointer-events: none; content: ""; opacity: 0;
  background: radial-gradient(460px circle at var(--sx, 50%) var(--sy, 0%), rgba(144, 196, 236, 0.1), transparent 62%);
  box-shadow: 0 34px 76px rgba(2, 8, 14, 0.42);
  transition: opacity 320ms ease; }
.view .project:hover, .view .project:focus-within, .view .profile-card:hover, .view .profile-card:has(.profile-card-link:focus-visible) {
  --lit: 1; --hot: 1; translate: 0 -4px; border-color: transparent; transform: none;
  background:
    linear-gradient(128deg, rgba(255, 255, 255, 0.07) 0%, rgba(255, 255, 255, 0) 32%),
    linear-gradient(180deg, rgba(144, 196, 236, 0.075), rgba(144, 196, 236, 0.026)),
    rgba(9, 18, 27, 0.26);
  box-shadow: 0 20px 50px rgba(2, 8, 14, 0.3); }
.js .view .project.reveal.visible:hover, .js .view .profile-card.reveal.visible:hover { transform: none; }
.view .project:hover::after, .view .project:focus-within::after, .view .profile-card:hover::after, .view .profile-card:has(.profile-card-link:focus-visible)::after { opacity: 1; }
/* with a hovering fine pointer the light follows it (script.js supplies --mx/--my), and the whole group answers:
   edges of neighbouring cards light up as the pointer comes near. Touch devices keep the light at the top edge. */
@media (hover: hover) and (pointer: fine) {
  .spot .view .project, .spot .view .profile-card { --sx: var(--mx, 50%); --sy: var(--my, 0%); }
  .spot .profile-cards:hover .profile-card, .spot .project-list:hover .project { --lit: 1; }
}
.view .project-card-trigger { border-radius: inherit; }
.view .project-card-trigger:focus-visible { outline: 2px solid var(--gold); outline-offset: -5px; }
.view .profile-card:has(.profile-card-link:focus-visible) { outline: 2px solid var(--gold); outline-offset: 3px; }
@supports not ((backdrop-filter: blur(1px)) or (-webkit-backdrop-filter: blur(1px))) {
  .view .project, .view .profile-card { background: #111e2a; }
}
@media (prefers-reduced-transparency: reduce) {
  .view .project, .view .profile-card { -webkit-backdrop-filter: none; backdrop-filter: none; background: #111e2a; }
  .hero-theory-visual .theory-panel { background: #0d1924; }
}

/* ---------- one radius scale: chips 6, controls 10, panels 16, dialogs 22 ---------- */
.button, .site-nav .nav-cta { border-radius: var(--r-md); }
.wordmark-mark, .lang-switch, .menu-toggle, .skip-link { border-radius: 8px; }
/* one keyboard focus ring on the night pages instead of the browser's square two-tone default; :where() keeps it
   below every component rule (cards and dialogs set their own gold or blue rings) */
:where(body.night) :where(a, button):focus-visible { outline: 2px solid var(--mint); outline-offset: 3px; }
.tags span { padding: 5px 11px; border-radius: 999px; }
.dialog-close { border-radius: 50%; background: rgba(8, 16, 24, 0.66); -webkit-backdrop-filter: blur(10px); backdrop-filter: blur(10px); }

/* ---------- controls catch the same light ---------- */
.button { transition: transform 180ms ease, filter 180ms ease, box-shadow 220ms ease, border-color 180ms ease, color 180ms ease, background 180ms ease; }
.button-primary, .button-primary:hover, .button-primary:focus-visible {
  background: linear-gradient(180deg, #a9d2f2 0%, #86bde8 100%);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.55), inset 0 -1px 0 rgba(8, 18, 27, 0.1), 0 10px 28px rgba(86, 146, 206, 0.22); }
.button-primary:hover, .button-primary:focus-visible { filter: brightness(1.08);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.7), inset 0 -1px 0 rgba(8, 18, 27, 0.1), 0 16px 38px rgba(110, 176, 236, 0.4); }
.button-gold, .button-gold:hover, .button-gold:focus-visible {
  background: linear-gradient(180deg, #f3b83d 0%, #e09800 100%);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.5), inset 0 -1px 0 rgba(60, 36, 0, 0.14), 0 10px 28px rgba(230, 159, 0, 0.2); }
.button-gold:hover, .button-gold:focus-visible { filter: brightness(1.08);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.65), inset 0 -1px 0 rgba(60, 36, 0, 0.14), 0 16px 40px rgba(230, 159, 0, 0.4); }
.button-ghost { background: rgba(144, 196, 236, 0.04); }
.site-nav .nav-cta { background: rgba(144, 196, 236, 0.045); transition: background 180ms ease, border-color 180ms ease, box-shadow 220ms ease; }
.site-nav .nav-cta:hover, .site-nav .nav-cta:focus-visible { border-color: var(--mint); background: rgba(144, 196, 236, 0.1); box-shadow: 0 8px 26px rgba(86, 146, 206, 0.22); }

/* the two words that carry the claim: gold foil, lit from above */
.hero h1 em {
  padding: 0.06em 0.1em 0.14em 0.03em; margin: -0.06em -0.1em -0.14em -0.03em;
  background: linear-gradient(180deg, #f8d078 0%, #eba91c 56%, #dc9400 100%);
  -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;
  filter: drop-shadow(0 0 24px rgba(230, 159, 0, 0.2)); }
/* availability: a calm beacon */
.hero-status .signal-dot, .signal-dot { box-shadow: 0 0 0 4px rgba(230, 159, 0, 0.14), 0 0 14px rgba(230, 159, 0, 0.5); }
@keyframes signal { 50% { box-shadow: 0 0 0 9px rgba(230, 159, 0, 0.02), 0 0 20px rgba(230, 159, 0, 0.3); } }

/* ---------- dialogs: a lit room behind glass ---------- */
.project-dialog, .contact-dialog, .explore-dialog {
  border: 0; border-radius: var(--r-xl); color: #f2f4f7;
  background:
    radial-gradient(62% 52% at 94% 0%, rgba(104, 170, 232, 0.15), transparent 70%),
    radial-gradient(52% 46% at 0% 100%, rgba(0, 98, 172, 0.2), transparent 72%),
    #0b1620;
  box-shadow: 0 0 0 1px rgba(144, 196, 236, 0.2), inset 0 1px 0 rgba(255, 255, 255, 0.06), 0 40px 120px rgba(0, 0, 0, 0.6);
  scrollbar-width: thin; scrollbar-color: rgba(144, 196, 236, 0.3) transparent; }
.project-dialog .section-dark, .project-dialog .dialog-project, .contact-dialog .contact-card { background: transparent; }
/* dialogs are lit from inside now, so the two faintest label styles get more ink: measured on the rendered pixels
   they sat at 4.6-5.0:1, now above 6:1 */
.diagram-context { color: rgba(221, 225, 229, 0.74); }
.map-node small, .map-core small { color: rgba(239, 243, 247, 0.66); }
/* the date at the right end of a dialog's first line must not sit under the close button, which floats in that
   corner while the dialog is a single column; it also never breaks in the middle of a year range */
.project-meta span + span { flex: none; white-space: nowrap; }
@media (max-width: 1040px) {
  .project-dialog .project-meta { padding-right: calc(72px - clamp(24px, 4.5vw, 56px)); }
}
.project-dialog::backdrop, .contact-dialog::backdrop, .explore-dialog::backdrop {
  background: rgba(4, 9, 15, 0.7); -webkit-backdrop-filter: blur(9px) saturate(120%); backdrop-filter: blur(9px) saturate(120%); }
/* ---------- LOGO & LOCKUP (Dec 2026) ----------
   From the delivery set yevkaya-logo/ (KULLANIM.md 1.2); the files in assets/images/logo/ are those files, byte for
   byte. The site speaks in the one-colour ivory version (#EFE7D6, made for dark ground).
   The lockup (mark + "Yaman Evkaya" + "Theoretical Physicist") is set here from its parts: the twisted-cord mark
   (yevkaya-logo-tekrenk-acik.svg) and live text in the lockup's own typefaces (Cormorant Garamond Medium; IBM
   Plex Mono, capitals, spaced). In the delivered lockup file the tagline is 6.5% of the height, 3.6px at header
   size; set as text it keeps the lockup's look and stays readable (never below 9px). The lockup file itself is
   used where it is large enough: the link-preview card.
   --bh is the height of the mark; name, gap and tagline follow the proportions of the lockup file.
   The ring sits 4.75% inside its image, so the mark is pulled left by that much to align the ring with the text
   column. Never stretched, rotated or recoloured; a quark's diameter clear around it. */
.wordmark { gap: 0; }
.brand { --bh: 56px; display: inline-flex; align-items: center; gap: calc(var(--bh) * 0.24); color: #efe7d6; }
.brand-mark { display: block; flex: none; width: var(--bh); height: var(--bh); max-width: none; margin-left: calc(var(--bh) * -0.0475); }
.brand-text { display: flex; flex-direction: column; align-items: flex-start; gap: max(5px, calc(var(--bh) * 0.08)); }
.brand-name { color: #efe7d6; font-family: var(--display); font-size: calc(var(--bh) * 0.42 + 1.5px); font-style: normal; font-weight: 500;
  letter-spacing: 0.004em; line-height: 0.9; white-space: nowrap; }
/* the lockup file's proportion (cap height 6.5% of the mark) with a floor of 10px; the spacing narrows with size
   so that at the floor the tagline stays about as long as the name, as in the file */
.brand-tag { color: #efe7d6; font-family: var(--mono); font-size: max(10px, calc(var(--bh) * 0.094)); font-weight: 400;
  letter-spacing: calc(var(--bh) * 0.02); line-height: 1; text-transform: uppercase; white-space: nowrap; }
.lg-header .brand { --bh: 50px; }
.brand-contact { --bh: 64px; margin-bottom: clamp(30px, 4vw, 44px); }
.footer-grid > .footer-brand { flex-direction: row; align-items: center; }
.brand-footer { --bh: 60px; }
@media (max-width: 820px) {
  .brand-header { --bh: 46px; }
  .brand-contact, .brand-footer { --bh: 52px; }
}
/* between the phone layout and 1024px the four navigation items leave no room for the name; the mark stands
   alone there and the link keeps its accessible name. Same on the narrowest legal pages. */
@media (min-width: 821px) and (max-width: 959px) { .site-header .brand-text { display: none; } }
@media (max-width: 420px) { .lg-header .brand-text { display: none; } }
/* ---------- PROJECT DIALOG LAYOUT (Dec 2026) ----------
   Opened project: label, title, abstract (and, for the thesis, the key figures) run across the full width; the facts sit
   beside the figure plate; the thesis adds four findings and a colophon below; one closing line holds the note or link on
   the left and the keywords centred in the remaining width. Below 1181px everything stacks in reading order. */
.project-dialog .dialog-foot { display: flex; flex-wrap: wrap; align-items: center; gap: 14px 28px; }
.project-dialog .dialog-foot .dialog-actions { margin: 0; }
.project-dialog .dialog-foot .dialog-note { margin: 0; }
.project-dialog .dialog-foot .tags { margin: 0; gap: 8px; }
@media (min-width: 1041px) and (max-width: 1180px) {        /* too narrow for the plate beside the facts: stack */
  .project-dialog .area-grid { grid-template-columns: 1fr; }
}
@media (min-width: 1181px) {
  .project-dialog .project-facts div { grid-template-columns: 124px 1fr; }
  .project-dialog .dialog-copy { display: contents; }
  .project-dialog .area-grid { row-gap: 0; align-items: start; }
  .project-dialog .dialog-copy > .project-meta { grid-column: 1 / -1; grid-row: 1; max-width: none; }
  .project-dialog .dialog-copy > h2 { grid-column: 1 / -1; grid-row: 2; margin-bottom: 14px; }
  .project-dialog .dialog-copy > .dialog-abstract { grid-column: 1 / -1; grid-row: 3; max-width: none; margin-bottom: 8px; }
  .project-dialog .dialog-copy > .project-highlights { grid-column: 1 / -1; grid-row: 4; }
  .project-dialog .dialog-copy > .project-facts { grid-column: 1; grid-row: 5; }
  .project-dialog .area-grid > .plate { grid-column: 2; grid-row: 5; align-self: start; margin-top: 28px; }
  .project-dialog .area-grid > .project-findings { grid-column: 1 / -1; grid-row: 6; }
  .project-dialog .area-grid > .project-colophon { grid-column: 1 / -1; grid-row: 7; }
  .project-dialog .area-grid > .dialog-foot { grid-column: 1 / -1; grid-row: 8; padding-top: 34px; }
  .project-dialog .dialog-foot .tags { flex: 1; justify-content: center; }
}
.nw { white-space: nowrap; }
/* key figures of the thesis: a ruled row of four, the number in the display serif and gold */
.project-highlights { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); margin: 26px 0 0;
  border-top: 1px solid var(--line-dark); border-bottom: 1px solid var(--line-dark); }
.highlight { min-width: 0; padding: 20px 22px 22px; border-left: 1px solid var(--line-dark); }
.highlight:first-child { padding-left: 0; border-left: 0; }
.highlight-value { margin: 0; color: var(--gold); font-family: var(--display); font-size: clamp(1.75rem, 2.35vw, 2.45rem);
  font-weight: 500; letter-spacing: -0.01em; line-height: 1; white-space: nowrap; font-variant-numeric: lining-nums; }
.highlight-unit { margin-left: 0.4em; color: rgba(230, 159, 0, 0.8); font-family: var(--mono); font-size: 0.6rem; font-weight: 400;
  letter-spacing: 0.12em; vertical-align: 0.35em; }
.highlight-label { margin: 13px 0 7px; color: var(--mint); font-family: var(--mono); font-size: 0.6rem; letter-spacing: 0.16em;
  line-height: 1.5; text-transform: uppercase; }
.highlight-text { margin: 0; color: rgba(239, 243, 247, 0.66); font-family: var(--serif); font-size: 0.86rem; line-height: 1.5; }
.highlight-text sub, .finding p sub, .dialog-abstract sub, .project-facts sub, .project-colophon sub, .highlight-value sub,
.highlight-unit sub, .highlight-text sup, .finding p sup, .project-facts sup, .project-colophon sup, .plate-note sup,
.plate-note sub, .highlight-unit sup { font-size: 72%; line-height: 0; }
/* findings: four ruled cards in two columns */
.project-findings { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin-top: 40px; }
.finding { padding: 22px 24px 24px; border: 1px solid var(--line-dark); border-radius: 14px;
  background: linear-gradient(180deg, rgba(144, 196, 236, 0.055), rgba(144, 196, 236, 0.012)); }
.finding h3 { margin: 0 0 11px; color: var(--gold); font-family: var(--mono); font-size: 0.62rem; font-weight: 400;
  letter-spacing: 0.16em; line-height: 1.5; text-transform: uppercase; }
.finding p { margin: 0; color: rgba(239, 243, 247, 0.74); font-family: var(--serif); font-size: 0.92rem; line-height: 1.62; }
/* colophon: scope, software, supervision in three columns under a hairline */
.project-colophon { display: grid; grid-template-columns: 1.5fr 1fr 1fr; gap: 14px 36px; margin: 30px 0 0; padding-top: 20px;
  border-top: 1px solid var(--line-dark); }
.project-colophon dt { margin: 0 0 7px; color: var(--mint); font-family: var(--mono); font-size: 0.6rem; letter-spacing: 0.16em;
  text-transform: uppercase; }
.project-colophon dd { margin: 0; color: rgba(239, 243, 247, 0.62); font-family: var(--serif); font-size: 0.86rem; line-height: 1.55; }
@media (max-width: 1040px) {
  .project-highlights { grid-template-columns: repeat(2, minmax(0, 1fr)); border-bottom: 0; }
  .highlight, .highlight:first-child { padding: 18px 18px 20px 0; border-left: 0; border-bottom: 1px solid var(--line-dark); }
  .highlight:nth-child(2n) { padding-left: 18px; border-left: 1px solid var(--line-dark); }
  .project-findings { margin-top: 0; }
  .project-colophon { margin-top: 0; }
}
@media (max-width: 720px) {
  .project-findings, .project-colophon { grid-template-columns: 1fr; }
}
@media (max-width: 480px) {
  .project-highlights { grid-template-columns: 1fr; }
  .highlight:nth-child(2n) { padding-left: 0; border-left: 0; }
}
/* Fig. 9 (heat engine): well, level pairing, T-S cycle */
.pl-wall { fill: none; stroke: rgba(239, 237, 234, 0.72); stroke-width: 1.5; stroke-linecap: square; }
.pl-lev-e { stroke: #90c4ec; stroke-width: 1.15; }
.pl-lev-o { stroke: var(--gold); stroke-width: 1.15; }
.pl-conn { fill: none; stroke: rgba(239, 243, 247, 0.4); stroke-width: 0.65; stroke-dasharray: 1.8 1.6; }
.pl-tip-c { fill: rgba(239, 243, 247, 0.62); }
.pl-ideal { fill: none; stroke: rgba(239, 243, 247, 0.5); stroke-width: 0.7; stroke-dasharray: 1.2 2.2; stroke-linecap: round; }
.pl-lg-doublet-g { stroke: var(--gold); stroke-width: 1.3; }
.pl-lg-limit { fill: none; stroke: rgba(239, 243, 247, 0.6); stroke-width: 1.1; stroke-dasharray: 1.3 2.4; stroke-linecap: round; }
/* Fig. 3–6 (profile): thin traces of sampled chains; superscripts in key values keep the line height */
.pl-trace { fill: none; stroke: #90c4ec; stroke-width: 0.9; stroke-linejoin: round; }
.pl-trace-g { fill: none; stroke: var(--gold); stroke-width: 0.9; stroke-linejoin: round; }
.highlight-value sup, .highlight-value sub { line-height: 0; }
.project-findings > .finding:only-child { grid-column: 1 / -1; }
/* hero: Fig. 1 and Fig. 2 side by side share one height; each card keeps its picture at the top and its caption at the bottom */
@media (min-width: 821px) {
  .hero-theory-visual { align-items: stretch; }
  .hero-theory-visual .theory-panel { display: flex; flex-direction: column; }
  .hero-theory-visual .theory-panel > figure { flex: 1 1 auto; display: flex; flex-direction: column; }
  .hero-theory-visual .flux-c2 > .f1c, .hero-theory-visual .f2-card > .f2c { margin-bottom: auto; }
  .hero-theory-visual .f2x .diagram-header { margin-bottom: 4px; }
}
.project-findings > .finding:only-child p { max-width: 92ch; }
/* Fig. 11 (poster): dashed companions of the curve styles */
.pl-curve-d { fill: none; stroke: #90c4ec; stroke-width: 1.1; stroke-dasharray: 3.2 2.4; stroke-linecap: round; stroke-linejoin: round; }
.pl-curve-gd { fill: none; stroke: var(--gold); stroke-width: 1.1; stroke-dasharray: 3.2 2.4; stroke-linecap: round; stroke-linejoin: round; }
.pl-curve-ivd { fill: none; stroke: rgba(241, 237, 230, 0.7); stroke-width: 1; stroke-dasharray: 3.2 2.4; stroke-linecap: round; stroke-linejoin: round; }
.pl-curve-ivs { fill: none; stroke: rgba(241, 237, 230, 0.95); stroke-width: 1.7; stroke-linejoin: round; stroke-linecap: round; }
/* Fig. 12 (muon counter): shower chain, wrapping, pulse pair, time axis */
.pl-pri { fill: none; stroke: rgba(241, 237, 230, 0.6); stroke-width: 1; stroke-linecap: round; }
.pl-pion { fill: none; stroke: rgba(241, 237, 230, 0.75); stroke-width: 1.1; stroke-dasharray: 2.2 1.8; }
.pl-foil { fill: none; stroke: rgba(241, 237, 230, 0.62); stroke-width: 0.7; stroke-dasharray: 2.4 1.7; stroke-linejoin: round; }
.pl-tape { fill: none; stroke: rgba(239, 243, 247, 0.3); stroke-width: 2; stroke-linejoin: round; }
.pl-hv { fill: none; stroke: rgba(239, 243, 247, 0.5); stroke-width: 0.8; stroke-linejoin: round; }
.pl-dim { fill: none; stroke: rgba(230, 159, 0, 0.75); stroke-width: 0.7; }
.pl-stem { fill: none; stroke: rgba(239, 243, 247, 0.26); stroke-width: 0.6; }
.pl-band-q { fill: rgba(144, 196, 236, 0.8); }
.pl-band-g { fill: rgba(230, 159, 0, 0.78); }
/* Fig. 10 (B.Sc. thesis): strip and chain, 2x2 block, bars */
.pl-bond-m { stroke-width: 1.5; }
.pl-bond-g { fill: none; stroke: rgba(230, 159, 0, 0.82); stroke-width: 1.15; stroke-linecap: round; }
.pl-brk { fill: none; stroke: rgba(239, 243, 247, 0.55); stroke-width: 0.9; stroke-linejoin: miter; }
.pl-bar-q { fill: rgba(144, 196, 236, 0.85); }
.pl-bar-g { fill: rgba(230, 159, 0, 0.88); }
.pl-bar-iv { fill: rgba(241, 237, 230, 0.8); }
.pl-bar-lim { fill: rgba(239, 243, 247, 0.26); }
.pl-lg-bond-g { stroke: var(--gold); stroke-width: 1.8; stroke-linecap: round; }
/* Fig. 7 (thesis): response maps and data panels */
.pl-curve-g { fill: none; stroke: var(--gold); stroke-width: 1.3; stroke-linejoin: round; stroke-linecap: round; }
.pl-dot-q { fill: #90c4ec; }
.pl-dot-g { fill: var(--gold); }
.pl-dot-iv { fill: rgba(241, 237, 230, 0.9); }
.pl-tg { fill: rgba(230, 159, 0, 0.95); }
.pl-band { fill: rgba(144, 196, 236, 0.1); }
.pl-mg { fill: rgba(230, 159, 0, 0.88); }
.pl-ml { fill: none; stroke: rgba(239, 237, 234, 0.85); stroke-width: 0.8; stroke-dasharray: 1.7 1.5; }
.pl-svg .pl-msite { fill: rgba(11, 22, 32, 0.55); }
.pl-svg .pl-vid { font-size: 6.2px; }
.pl-svg .pl-srcq { fill: rgba(239, 237, 234, 0.72); font-size: 8.4px; }
.pl-lg-mg { fill: rgba(230, 159, 0, 0.88); }
.pl-lg-curve-g { fill: none; stroke: var(--gold); stroke-width: 1.4; }
.pl-lg-ml { fill: none; stroke: rgba(239, 237, 234, 0.85); stroke-width: 1; stroke-dasharray: 1.9 1.6; }
.pl-lg-src { fill: none; stroke: rgba(239, 237, 234, 0.72); stroke-width: 1; stroke-dasharray: 2.2 2.3; }
/* ---------- HERO QUOTE (Dec 2026) ----------
   Atatürk: "Hayatta en hakiki mürşit ilimdir, fendir." Kept in Turkish on every language version (lang="tr").
   Wide screens: one line in the title row, right of the title, in the middle of the light beams; the name comes out
   of its lower right like a signature. The paragraph below runs wide and stops short of the signature. */
.hero-quote { margin: 28px 0 0; padding: 0; color: #efe7d6; }
.hero-quote blockquote { margin: 0; }
.hero-quote p { margin: 0; color: #efe7d6; font-family: var(--display); font-size: clamp(1.4rem, 5.6vw, 1.75rem); font-style: italic;
  font-weight: 500; letter-spacing: -0.005em; line-height: 1.18; text-wrap: balance; text-shadow: 0 0 28px rgba(144, 196, 236, 0.22); }
.hero-quote-mark { color: var(--gold); font-style: normal; }
.hero-quote-mark:first-child { margin-right: 0.06em; }
.hero-quote-mark:last-child { margin-left: 0.04em; }
/* below the quote: Atatürk's signature (assets/images/ataturk-imza.svg, vector, in the lockup's ivory) and his name
   set upright beneath it in the site's label style */
.hero-quote figcaption { display: flex; flex-direction: column; align-items: flex-end; gap: 4px; margin-top: 10px; }
.hero-quote-sig { display: block; width: auto; height: 40px; max-width: none; opacity: 0.92; }
.hero-quote-name { color: var(--gold); font-family: var(--mono); font-size: 0.6rem; font-style: normal;
  font-weight: 400; letter-spacing: 0.22em; text-transform: uppercase; white-space: nowrap; }
@media (max-width: 820px) { .hero-quote figcaption { align-items: flex-start; } }
@media (min-width: 821px) and (max-width: 1179px) {
  /* not enough width beside the title: one line under the buttons, right-aligned, signed below */
  .hero-copy { grid-template-areas: "eyebrow status" "title title" "intro intro" "actions actions" "quote quote"; }
  .hero-quote { grid-area: quote; justify-self: end; margin: 12px 0 0; text-align: right; }
  .hero-quote p { font-size: 1.3rem; white-space: nowrap; }
}
@media (min-width: 1180px) {
  .hero-copy { grid-template-columns: minmax(0, 1fr) auto; column-gap: clamp(36px, 3vw, 64px);
    grid-template-areas: "eyebrow status" "title quote" "intro intro" "actions actions"; }
  .hero-status { flex-wrap: nowrap; white-space: nowrap; justify-self: end; }
  /* margin-right moves the quote left, under the centre of the beams (they fan out from the upper right) */
  .hero-quote { grid-area: quote; position: relative; align-self: center; justify-self: end; margin: 0 clamp(24px, 4.2vw, 96px) 0 0; text-align: right; }
  .hero-quote p { font-size: clamp(1.45rem, 1.75vw, 2.1rem); white-space: nowrap; }
  /* the signature hangs below the quote without taking room in the grid */
  .hero-quote figcaption { position: absolute; top: calc(100% + 6px); right: 0; margin: 0; }
  .hero-quote-sig { height: clamp(34px, 2.9vw, 52px); }
  .hero-intro { max-width: min(calc(100% - 360px), 108ch); }
}
/* the landing fits the window (script.js): no scrolling on the home view */
@media (min-width: 821px) { html.home-fit { overflow: hidden; } }
/* ===== END DESIGN SYSTEM v4 ===== */
"""

def _beams():
    """Light shafts for the atmosphere: bell-shaped wedges of a conic gradient that fan down and to the left from a
    point above the upper right corner. Angles are measured clockwise from straight down; alphas are the peak values."""
    rays = [(13, 5.0, 0.068, "144, 196, 236"), (27, 3.2, 0.052, "120, 180, 240"), (41, 7.5, 0.098, "150, 202, 240"),
            (57, 4.0, 0.058, "110, 172, 236"), (68, 3.0, 0.046, "236, 176, 62"), (80, 5.5, 0.056, "144, 196, 236")]
    bell = ((-1, 0), (-0.62, 0.2), (-0.3, 0.72), (0, 1), (0.3, 0.72), (0.62, 0.2), (1, 0))
    stops = ["transparent 0deg"]
    for c, w, a, rgb in rays:
        stops += [f"rgba({rgb}, {a * f:.4f}) {c + k * w:.2f}deg" for k, f in bell]
    stops.append("transparent 360deg")
    return "conic-gradient(from 180deg at 86% 4%, " + ", ".join(stops) + ")"

def build():
    css = open(CSS).read()
    css = re.sub(r"/\* ===== FONTS \(managed.*?/\* ===== END FONTS ===== \*/\n", "", css, flags=re.S)
    css = re.sub(r"\n/\* ===== DESIGN SYSTEM v4 \(managed\) ===== \*/.*?/\* ===== END DESIGN SYSTEM v4 ===== \*/\n", "\n", css, flags=re.S)
    design = DESIGN.replace("__FIG1_KEYFRAMES__", open(FIG1).read() if os.path.exists(FIG1) else "")
    design = design.replace("__ATM_BEAMS__", _beams())
    # the blocks written by tools/fig1.py and tools/fig2.py stay the last blocks of the file, after the design system, in that order
    tail = ""
    for n in (1, 2):
        f = re.search(r"/\* ===== FIG%d CARD \+ DETAIL \(managed by tools/fig%d\.py\) ===== \*/.*?/\* ===== END FIG%d CARD \+ DETAIL ===== \*/\n?" % (n, n, n), css, flags=re.S)
        if f:
            css = css[:f.start()] + css[f.end():]
            tail += "\n" + f.group(0).rstrip("\n") + "\n"
    css = FONTS + css.rstrip() + "\n" + design + tail
    open(CSS, "w").write(css)
    print("styles.css:", len(css))

if __name__ == "__main__":
    build()
