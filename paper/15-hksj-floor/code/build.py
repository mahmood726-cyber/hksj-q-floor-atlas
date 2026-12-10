"""Fill tables and figures into manuscript_source.md; write manuscript.md and manuscript.docx."""
from __future__ import annotations

import json
import re
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
S = json.loads((ROOT / "results" / "summary.json").read_text(encoding="utf-8"))
KS = [("2", "2"), ("3-4", "3–4"), ("5-9", "5–9"), (">=10", "≥10")]


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def pct(n, d):
    return f"{n:,} ({100 * n / d:.1f})"


def np_(block, key):
    return pct(block[key + "_n"], block["n"])


def ratio(b):
    return f"{b['ratio_q50']:.2f} ({b['ratio_q25']:.2f}–{b['ratio_q75']:.2f})"


def tables():
    c, p, n = S["characteristics"], S["primary"], S["primary"]["n"]
    m = c["measure"]
    rows = [["Reviews", f"{p['reviews']:,}"], ["Meta-analyses", f"{n:,}"],
            ["Study results", f"{c['studies']:,}"],
            ["Studies per meta-analysis, median (IQR; maximum)",
             f"{c['k_median']:.0f} ({c['k_q25']:.0f}–{c['k_q75']:.0f}; {c['k_max']})"]]
    rows += [[f"Meta-analyses with {lab} studies", pct(c["k_strata"][k], n)] for k, lab in KS]
    rows += [["Binary: risk ratio", pct(m["RR"], n)], ["Binary: odds ratio", pct(m["OR"], n)],
             ["Binary: Peto odds ratio", pct(m["PETO"], n)], ["Binary: risk difference", pct(m["RD"], n)],
             ["Continuous: mean difference", pct(m["MD"], n)],
             ["Continuous: standardised mean difference", pct(m["SMD"], n)],
             ["Generic inverse variance: ratio", pct(m["GIV_RATIO"], n)],
             ["Generic inverse variance: difference", pct(m["GIV_DIFF"], n)],
             ["Between-study variance estimated as zero", np_(p, "tau2_zero")],
             ["A study label appears more than once", pct(c["dup_label"], n)]]
    t1 = "**Table 1.** Meta-analyses analysed.\n\n" + table(["Characteristic", "n (%)"], rows)

    groups = [("All", p)] + [(f"{lab} studies", S["by_k"][k]) for k, lab in KS] + [
        ("Binary", S["by_dtype"]["binary"]), ("Continuous", S["by_dtype"]["continuous"]),
        ("Generic inverse variance", S["by_dtype"]["giv"]),
        ("Between-study variance zero", S["tau2_zero_subset"]),
        ("Between-study variance above zero", S["tau2_pos_subset"])]
    rows = [[g, f"{b['n']:,}", np_(b, "binds"), ratio(b), np_(b, "narrower_than_wald"),
             np_(b, "changes"), f"{b['changes_ci'][0]:.1f}–{b['changes_ci'][1]:.1f}"] for g, b in groups]
    t2 = ("**Table 2.** How often the floor acts, how much it widens the interval, and the primary outcome. "
          "Width ratio: floored ÷ unfloored width, median (IQR), where q < 1. Primary outcome: the floor removes "
          "exclusion of the null; 95% CI from resampling reviews.\n\n"
          + table(["Group", "n", "Floor acts, n (%)", "Width ratio", "Unfloored narrower than Wald, n (%)",
                   "Primary outcome, n (%)", "95% CI"], rows))

    rows = [[g, f"{b['n']:,}", np_(b, "sig_un"), np_(b, "sig_fl"), np_(b, "sig_wald"), np_(b, "sig_hb"),
             np_(b, "fl_vs_hb")] for g, b in groups[:5] + [
        ("Handbook selects HKSJ", S["handbook_hksj"]), ("Handbook selects Wald-type", S["handbook_wald"])]]
    t3 = ("**Table 3.** Meta-analyses whose 95% interval excludes the null, by method, n (%).\n\n"
          + table(["Group", "n", "HKSJ unfloored", "HKSJ floored", "Wald-type", "Handbook rule",
                   "Floored and Handbook disagree"], rows))

    r, f = S["review_level"], S["first_per_review"]
    rows = []
    for key, lab in (("changes", "Floor changes conclusion (primary)"), ("binds", "Floor acts"),
                     ("narrower_than_wald", "Unfloored narrower than Wald"),
                     ("fl_vs_hb", "Floored and Handbook disagree")):
        rows.append([lab, f"{p[key + '_pct']:.1f}", pct(r[key + "_any_n"], r["reviews"]),
                     f"{r[key + '_mean_within_pct']:.1f}", pct(f[key + "_n"], f["n"])])
    t4 = ("**Table 4.** The same results per meta-analysis and per review.\n\n"
          + table(["Measure", f"Per meta-analysis, % (n = {p['n']:,})", "Reviews with at least one, n (%)",
                   "Mean within-review %", "One analysis per review, n (%)"], rows))

    rows = [[k, f"{b['n']:,}", f"{b['binds_pct']:.1f}", ratio(b), f"{b['narrower_than_wald_pct']:.1f}",
             np_(b, "changes"), f"{b['fl_vs_hb_pct']:.1f}"] for k, b in S["sensitivity"].items()]
    t5 = ("**Table 5.** Sensitivity analyses.\n\n"
          + table(["Analysis", "n", "Floor acts, %", "Width ratio, median (IQR)",
                   "Unfloored narrower than Wald, %", "Primary outcome, n (%)",
                   "Floored and Handbook disagree, %"], rows))

    # Jackson 2017, Table 3 (REML row) and the n = 2 text of section 6
    j3, j2 = S["jackson"]["k>=3"], S["jackson"]["k=2"]
    R = json.loads((ROOT / "results" / "review_check.json").read_text(encoding="utf-8"))["jackson_default"]
    spec = [("τ² > 0, q > 1", "27.5", j3, "k3", "g1"),
            ("τ² > 0, q ≤ 1, HKSJ wider than Wald-type", "29.8", j3, "k3", "g5"),
            ("τ² > 0, q ≤ 1, HKSJ not wider", "3.9", j3, "k3", "g7_8"),
            ("τ² = 0, q > 1", "0.7", j3, "k3", "g9"),
            ("τ² = 0, q ≤ 1, HKSJ wider", "15.6", j3, "k3", "g13"),
            ("τ² = 0, q ≤ 1, HKSJ not wider", "22.5", j3, "k3", "g16"),
            ("Two studies: τ² > 0", "36.5", j2, "k2", "g1_or_5"),
            ("Two studies: τ² = 0, HKSJ wider", "51.5", j2, "k2", "g13"),
            ("Two studies: τ² = 0, HKSJ not wider", "12.0", j2, "k2", "g16")]
    rows = [[lab, jv, f"{ours[g]:.1f}", f"{R[k]['pos' if g == 'g1_or_5' else g]:.1f}"]
            for lab, jv, ours, k, g in spec]
    assert (R["k3_n"], R["k2_n"]) == (j3["n"], j2["n"]), (R["k3_n"], R["k2_n"])
    t6 = ("**Table 6.** Comparison with Jackson et al. [7] (first binary meta-analysis per review, odds ratio, "
          f"REML), % of meta-analyses. Three or more studies: Jackson n = 1,376, present study n = {j3['n']}. "
          f"Two studies: n = 602 and {j2['n']}. Jackson's groups 7 and 8 are combined. Last column: the present "
          "analyses refitted with metafor at its default convergence setting.\n\n"
          + table(["Group", "Jackson 2017", "Present study", "Present study, metafor default"], rows))
    return [t1, t2, t3, t4, t5, t6]


FIGS = [
    ("figure1_flow.png", "Figure 1", "Selection of meta-analyses.",
     "Flow diagram. 21,288 meta-analyses in 595 review files; 188 from older review versions removed; 5,542 "
     "without a single overall estimate removed; 2 with observed-minus-expected data and 6,193 with fewer than "
     "two estimable studies removed; none lost for an unrecovered effect measure; 9,363 from 534 reviews analysed."),
    ("figure2_frequency.png", "Figure 2",
     "By number of studies. A: percentage in which the floor acts (q < 1); percentage in which Cochran's "
     "Q/(k − 1) is below 1, with the percentage expected if there were no heterogeneity (chi-square reference); "
     "and percentage in which unfloored HKSJ is narrower than the Wald-type interval. B: percentage in which the floor removes exclusion of the null, "
     "with 95% intervals from resampling reviews.",
     "Two panels. Panel A: the floor acts in 61, 72, 63 and 51 per cent of meta-analyses with 2, 3 to 4, 5 to 9 "
     "and 10 or more studies; Cochran's Q divided by k minus 1 is below 1 in 61, 49, 33 and 20 per cent, "
     "against 68, 62, 58 and 55 expected without heterogeneity; unfloored HKSJ is narrower "
     "than Wald-type in 11, 16, 18 and 22 per cent. Panel B: the floor changes the conclusion in 9.9, 8.2, 4.3 "
     "and 2.4 per cent."),
    ("figure3_width_ratio.png", "Figure 3",
     "Cumulative distribution of the ratio of floored to unfloored interval width, among "
     "meta-analyses where the floor acts. The axis stops at 100; some two-study analyses lie beyond it, "
     "including those with identical estimates (infinite ratio).",
     "Four cumulative curves on a log scale. The curve for 10 or more studies rises fastest, with a median ratio "
     "near 1.07; 5 to 9 studies near 1.13; 3 to 4 studies near 1.28; two studies far slower, with a median near "
     "2.3 and a long tail beyond 10."),
    ("figure4_methods.png", "Figure 4",
     "Percentage of meta-analyses whose 95% interval excludes the null, by method and number of studies.",
     "Grouped bars. With two studies: unfloored 10 per cent, floored under 1, Wald-type and Handbook rule 23. "
     "With 3 to 4 studies: 17, 9, 29 and 19. With 5 to 9: 32, 28, 43 and 33. With 10 or more: 63, 60, 65 and 62."),
]


def figures_md():
    return "\n\n".join(f"![{alt}](figures/{name})\n\n**{num}.** {legend}\n\n*Alt text:* {alt}"
                       for name, num, legend, alt in FIGS)


def add_runs(par, text):
    for piece in re.split(r"(\*\*.+?\*\*|`.+?`|\*Alt text:\*)", text):
        if not piece:
            continue
        if piece.startswith("**"):
            par.add_run(piece[2:-2]).bold = True
        elif piece.startswith("`"):
            par.add_run(piece[1:-1]).font.name = "Consolas"
        elif piece == "*Alt text:*":
            par.add_run("Alt text:").italic = True
        else:
            par.add_run(piece)


def docx(md):
    doc = Document()
    st = doc.styles["Normal"]
    st.font.name, st.font.size = "Calibri", Pt(11)
    for s in ("Title", "Heading 1", "Heading 2"):
        doc.styles[s].font.color.rgb = RGBColor(0, 0, 0)
    doc.styles["Title"].font.size = Pt(18)
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Inches(1)
    lines, i = md.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.startswith("|"):
            block = []
            while i < len(lines) and lines[i].startswith("|"):
                block.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            block = [block[0]] + block[2:]
            t = doc.add_table(rows=len(block), cols=len(block[0]))
            t.style = "Table Grid"
            for r, row in enumerate(block):
                for c, text in enumerate(row):
                    par = t.cell(r, c).paragraphs[0]
                    add_runs(par, text)
                    for run in par.runs:
                        run.font.size = Pt(8.5)
                        if r == 0:
                            run.bold = True
            header = OxmlElement("w:tblHeader")
            header.set(qn("w:val"), "true")
            t.rows[0]._tr.get_or_add_trPr().append(header)
            doc.add_paragraph()
            continue
        m = re.match(r"!\[(.*)\]\((.*)\)$", line)
        if m:
            shape = doc.add_picture(str(ROOT / m.group(2)), width=Inches(6.1))
            shape._inline.docPr.set("descr", m.group(1))
        elif line.startswith("# "):
            doc.add_heading(line[2:], 0)
        elif line.startswith("## "):
            doc.add_heading(line[3:], 1)
        elif line.startswith("### "):
            doc.add_heading(line[4:], 2)
        elif line.startswith("- "):
            add_runs(doc.add_paragraph(style="List Bullet"), line[2:])
        else:
            add_runs(doc.add_paragraph(), line)
        i += 1
    doc.core_properties.author = "Mahmood Ahmad"
    doc.core_properties.title = md.split("\n")[0][2:]
    doc.save(ROOT / "manuscript.docx")


def main():
    md = (ROOT / "code" / "manuscript_source.md").read_text(encoding="utf-8")
    for n, t in enumerate(tables(), 1):
        md = md.replace("{{TABLE%d}}" % n, t)
    md = md.replace("{{FIGURES}}", figures_md())
    assert "{{" not in md
    (ROOT / "manuscript.md").write_text(md, encoding="utf-8", newline="\n")
    docx(md)
    body = md.split("## Introduction")[1].split("## Abbreviations")[0]
    body = "\n".join(x for x in body.split("\n") if not x.startswith("|") and not x.startswith("**Table"))
    abstract = md.split("## Abstract")[1].split("## Introduction")[0]
    print("abstract words", len(abstract.split()), "body words", len(body.split()))


if __name__ == "__main__":
    main()
