"""The small-change diagrams of tomspecs.dev (/flow/#small-change), in the style of the
other diagrams in assets/diagrams/ (light canvas, lane panels, gate pills).

Output: ../assets/diagrams/<name>.svg. The Medium article uses them as PNGs:
bash export_png.sh <png-folder> small-change-paths small-change-steps
Run: python3 _diagram_src/small_change.py
"""

from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets" / "diagrams"
FONT = "Inter, -apple-system, Segoe UI, Roboto, sans-serif"

LANES = {  # fill, stroke, box stroke
    "spec": ("#FFF7ED", "#F3D6BE", "#EBCBAE"),
    "code": ("#EAF4FA", "#BFD9EA", "#BFD9EA"),
    "grey": ("#EEF2F6", "#D7E1EA", "#CBD6E0"),
    "change": ("#EDF7F1", "#C8E4D2", "#AFD8BF"),
}

STYLE = """
    .ttl{font-size:13.5px;font-weight:700;fill:#0E2841;letter-spacing:.04em;text-transform:uppercase}
    .lbl{font-size:13px;font-weight:600;fill:#0E2841}
    .lblw{font-size:13px;font-weight:700;fill:#fff}
    .cap{font-size:11.5px;fill:#41576C}
    .capw{font-size:11.5px;fill:#B9CCDC}
    .mono{font-size:12px;font-weight:700;fill:#0E2841;font-family:'JetBrains Mono',ui-monospace,Menlo,monospace}
    .monoc{font-size:12px;font-weight:600;fill:#41576C;font-family:'JetBrains Mono',ui-monospace,Menlo,monospace}
    .note{font-size:11.5px;font-weight:600;fill:#0E2841}
    .muted{font-size:12px;font-weight:600;fill:#7B8D9C;font-style:italic}
    .lu{font-size:11.5px;font-weight:600;fill:#A02B93}
    .lg{font-size:11.5px;font-weight:600;fill:#1F8A5B}
    .gate{font-size:12px;font-weight:700;fill:#fff;font-family:'JetBrains Mono',ui-monospace,Menlo,monospace}
    .edge{stroke:#41576C;stroke-width:1.6;fill:none}
    .edgeC{stroke:#0F7FB0;stroke-width:1.8;fill:none}
    .edgeU{stroke:#A02B93;stroke-width:1.6;fill:none;stroke-dasharray:6 5}
"""


def markers(p):
    out = []
    for k, c in (("a", "#41576C"), ("c", "#0F7FB0"), ("u", "#A02B93")):
        out.append(f'<marker id="{p}-{k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" '
                   f'orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>')
    return "".join(out)


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class D:
    def __init__(self, p, w, h, title, desc):
        self.p, self.w, self.h, self.title, self.desc, self.b = p, w, h, title, desc, []

    def add(self, s):
        self.b.append(s)

    def text(self, x, y, s, cls, anchor="middle"):
        a = "" if anchor == "start" else f' text-anchor="{anchor}"'
        self.add(f'<text x="{x}" y="{y}"{a} class="{cls}">{esc(s)}</text>')

    def lane(self, x, y, w, h, kind, title):
        f, s, _ = LANES[kind]
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{f}" stroke="{s}"/>')
        self.text(x + 20, y + 26, title, "ttl", "start")

    def box(self, x, y, w, h, kind, head, caps, dashed=False, dark=False):
        if dark:
            self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#0E2841" stroke="#0E2841"/>')
        else:
            dash = ' stroke-dasharray="6 4"' if dashed else ""
            self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FFFFFF" stroke="{LANES[kind][2]}"{dash}/>')
        n = 1 + len(caps)
        y0 = y + h / 2 - (n * 16) / 2 + 12
        self.text(x + w / 2, y0, head, "lblw" if dark else "lbl")
        for i, c in enumerate(caps):
            self.text(x + w / 2, y0 + 17 + i * 15.5, c, "capw" if dark else "cap")

    def pill(self, cx, cy, label):
        w = 14 + 8 * len(label)
        self.add(f'<rect x="{cx - w / 2}" y="{cy - 11}" width="{w}" height="22" rx="11" fill="#0F7FB0"/>')
        self.text(cx, cy + 4.5, label, "gate")

    def review(self, cx, y, label="your review"):
        w = 13 + 6.4 * len(label)
        self.add(f'<rect x="{cx - w / 2}" y="{y}" width="{w}" height="20" rx="10" fill="#E6F5EC" stroke="#9ED3B3"/>')
        self.text(cx, y + 14, label, "note")

    def arrow(self, d, cls="edge", m="a"):
        self.add(f'<path d="{d}" class="{cls}" marker-end="url(#{self.p}-{m})"/>')

    def svg(self):
        return (f'<svg viewBox="0 0 {self.w} {self.h}" xmlns="http://www.w3.org/2000/svg" font-family="{FONT}" '
                f'role="img" aria-label="{esc(self.title)}">\n<title>{esc(self.title)}</title>\n<desc>{esc(self.desc)}</desc>\n'
                f'<defs>\n  {markers(self.p)}\n  <style>{STYLE}  </style>\n</defs>\n\n'
                f'<rect x="0" y="0" width="{self.w}" height="{self.h}" rx="22" fill="#F4F8FB"/>\n'
                + "\n".join(self.b) + "\n</svg>\n")


def paths():
    d = D("sp", 1120, 486, "Two paths for a change",
          "The full change mode of tom_specs runs a change through Phase 0, the specification phases, the code "
          "phases, acceptance and Phase 8C with about nine gates. The short path, tom_specs_small_change, runs it in two "
          "phases with gates GS1 and GS2. Both end with a tested pull request. A change too large for the short path "
          "continues in the full change mode, nothing lost.")
    # full change mode
    d.lane(16, 34, 1088, 152, "grey", "Full change mode · tom_specs")
    d.text(1084, 60, "about nine gates and a dozen reviews", "muted", "end")
    boxes = [
        ("0 · Intent and Impact", ["intent rounds, impact walk,", "impact result, acceptance"]),
        ("1–3 · Specification", ["update walk, section walk,", "iterations, waves"]),
        ("4–6 · Code", ["clone, CodeSpecs and IR", "delta, tests, implementation"]),
        ("7 · Acceptance", ["the application", "candidate, scoped"]),
        ("8C · Regression", ["final documents,", "branch against impact"]),
    ]
    pills = ["G0", "G1–3", "G4–6", "G7"]
    bw, gap, x0, y0, bh = 170, 47, 30, 76, 92
    for i, (h, c) in enumerate(boxes):
        x = x0 + i * (bw + gap)
        d.box(x, y0, bw, bh, "grey", h, c)
        if i < 4:
            d.arrow(f"M{x + bw} {y0 + bh / 2} L{x + bw + gap - 2} {y0 + bh / 2}")
            d.pill(x + bw + gap / 2, y0 + bh / 2, pills[i])
    # short path
    d.lane(16, 254, 818, 152, "change", "Short path · small change")
    d.text(814, 280, "tom_specs_small_change · two gates, three reviews", "muted", "end")
    d.box(30, 296, 260, bh, "change", "S1 · Intent and Impact", ["one step, one review", "size check: more than 12 sections?"])
    d.arrow(f"M290 {296 + bh / 2} L384 {296 + bh / 2}")
    d.pill(337, 296 + bh / 2, "GS1")
    d.box(386, 296, 434, bh, "change", "S2 · Update, Implementation, Close",
          ["one walk over the impact set · delta, tests, code", "regression · final documents · change summary"])
    # pull request
    pr_x, pr_w = 878, 212
    d.box(pr_x, 296, pr_w, bh, "grey", "Tested pull request", ["record in the change folder", "the release process merges"], dark=True)
    d.arrow(f"M820 {296 + bh / 2} L{pr_x - 2} {296 + bh / 2}")
    d.pill(849, 296 + bh / 2, "GS2")
    last_cx = x0 + 4 * (bw + gap) + bw / 2
    d.arrow(f"M{last_cx} {y0 + bh} L{last_cx} 294")
    d.pill(last_cx, 222, "G8C")
    # hand-over
    d.arrow("M280 294 C280 236 160 240 160 172", "edgeU", "u")
    d.text(292, 226, "too large? continue the same change", "lu", "start")
    d.text(292, 241, "in the full change mode, nothing lost", "lu", "start")
    d.text(560, 452, "The short path keeps the impact walk, the branch, the marked changes, the regression and the pull request.", "muted")
    return d.svg()


def steps():
    d = D("ss", 1120, 446, "The short path step by step",
          "Phase S1: 00 Start the Change, 01 Intent and Impact with your review, gate GS1. Phase S2: 02 Update the "
          "Specification with your review, 03 Delta, Tests and Implementation (only when the project has code), 04 Close "
          "the Change with your review, gate GS2, and the pull request. Everything lives in one change folder.")
    d.lane(16, 20, 356, 252, "change", "S1 · Intent and Impact")
    d.box(30, 96, 112, 112, "change", "00 Start", ["change id, branch,", "folder, base commit"])
    d.box(166, 96, 192, 112, "change", "01 Intent and Impact", ["effect and exclusions,", "impact walk, effort,", "size check"])
    d.arrow("M142 152 L164 152")
    d.arrow("M310 96 C310 62 214 62 214 94", "edgeU", "u")
    d.text(262, 58, "again with your answers", "lu")
    d.review(262, 220)
    d.arrow("M358 152 L404 152", "edgeC", "c")
    d.pill(386, 152, "GS1")
    d.lane(412, 20, 692, 252, "change", "S2 · Update, Implementation and Close")
    d.box(426, 96, 150, 112, "change", "02 Update", ["the Project Idea, the", "Blueprint, Phase 3:", "one walk, no waves"])
    d.box(598, 96, 150, 112, "change", "03 Delta and Code", ["CodeSpecs and IR delta,", "tests marked, code,", "suites run"], dashed=True)
    d.box(770, 96, 150, 112, "change", "04 Close", ["regression, final", "documents, change", "summary"])
    d.arrow("M576 152 L596 152")
    d.arrow("M748 152 L768 152")
    d.arrow("M920 152 L976 152", "edgeC", "c")
    d.pill(948, 152, "GS2")
    d.box(978, 96, 112, 112, "grey", "Pull request", ["post-gate:", "tested, recorded,", "not merged"], dark=True)
    d.review(501, 220)
    d.text(673, 234, "only with code", "muted")
    d.review(845, 220, "your review = acceptance")
    # change folder
    d.lane(16, 290, 1088, 136, "grey", "One change folder · the full change mode can take it over at any time")
    d.text(36, 340, "<spec-root>/changes/chg3_alcm-user-birthdate/", "mono", "start")
    d.text(36, 362, "  change_intend.md   impact_evaluation.md  (§ Impact set, § Size check)   change_summary.md", "monoc", "start")
    d.text(36, 384, "  00_Change Intent and Impact/02_Impact/01_Walk/   S2_Update/   S3_Implementation/   S4_Close/   gates/", "monoc", "start")
    d.text(36, 408, "branch change/<id> · base commit · changeId in every revision entry · one change at a time per project", "cap", "start")
    return d.svg()


DIAGRAMS = {"small-change-paths": paths, "small-change-steps": steps}

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in DIAGRAMS.items():
        (OUT / f"{name}.svg").write_text(fn(), encoding="utf-8")
    print("written:", ", ".join(DIAGRAMS))
