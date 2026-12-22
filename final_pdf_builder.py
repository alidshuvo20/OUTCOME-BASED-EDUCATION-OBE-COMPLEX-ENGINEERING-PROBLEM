import base64
import re
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
md_path = BASE_DIR / "STA281_Actual_Project_Technical_Report.md"
text = md_path.read_text(encoding="utf-8")

# Map sections / chart names to actual image files
chart_files = [
    "phase1_bar_smoker.png",
    "phase1_pie_sex.png",
    "phase1_histogram_charges.png",
    "phase1_freq_polygon_charges.png",
    "phase1_ogive_charges.png",
    "phase1_boxplot_charges.png",
    "phase1_boxplot_charges_by_smoker.png",
    "phase2_scatter_regression_age_charges.png",
    "phase2_scatter_regression_bmi_charges.png",
    "phase3_binomial_pmf.png",
    "phase3_clt_demonstration.png",
    "phase4_confidence_intervals.png",
    "phase4_two_sample_boxplot.png",
    "kaggle_style_correlation_heatmap.png",
    "kaggle_style_group_comparison.png",
]

# If markdown doesn't have ![...](...) tags, append chart gallery at end with embedded base64
gallery_parts = ["\n---\n\n## Appendix: Embedded Charts\n"]
for name in chart_files:
    p = BASE_DIR / name
    if p.exists():
        b64 = base64.b64encode(p.read_bytes()).decode("utf-8")
        gallery_parts.append(f"### {name}\n<img src='data:image/png;base64,{b64}' style='max-width:100%;height:auto;margin:8px 0;'/>\n")

full_text = text + "\n" + "\n".join(gallery_parts)

# Convert markdown-ish to simple HTML
lines = full_text.splitlines()
html_lines = []
table_rows = []
in_table = False

def flush_table():
    global table_rows, in_table
    if table_rows:
        html_lines.append("<table border='1' cellspacing='0' cellpadding='5' style='border-collapse:collapse;margin:10px 0;'>")
        for i, row in enumerate(table_rows):
            cells = [c.strip() for c in row.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-+:?", c) for c in cells):
                continue
            tag = "th" if i == 0 else "td"
            html_lines.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in cells) + "</tr>")
        html_lines.append("</table>")
        table_rows = []
    in_table = False

for line in lines:
    s = line.strip()
    if s.startswith("|") and s.endswith("|"):
        in_table = True
        table_rows.append(s)
        continue
    else:
        if in_table:
            flush_table()

    if s.startswith("### "):
        html_lines.append(f"<h3>{s[4:]}</h3>")
    elif s.startswith("## "):
        html_lines.append(f"<h2>{s[3:]}</h2>")
    elif s.startswith("# "):
        html_lines.append(f"<h1>{s[2:]}</h1>")
    elif s.startswith("---"):
        html_lines.append("<hr/>")
    elif s.startswith("- "):
        html_lines.append(f"<li>{s[2:]}</li>")
    elif s.startswith("<img") or s.startswith("<div><img"):
        html_lines.append(s)
    elif s:
        s_fmt = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", s)
        s_fmt = re.sub(r"`(.*?)`", r"<code>\1</code>", s_fmt)
        html_lines.append(f"<p>{s_fmt}</p>")

if in_table:
    flush_table()

html = """<!DOCTYPE html>
<html><head><meta charset="utf-8"><title>STA281 Final Technical Report</title>
<style>
body { font-family: Arial, sans-serif; margin: 36px; line-height: 1.55; }
h1, h2, h3 { color: #12355b; }
table { border-collapse: collapse; margin: 10px 0; }
th, td { border: 1px solid #999; padding: 6px 9px; text-align: left; }
th { background: #e9f0f8; }
code { background: #f1f1f1; padding: 2px 4px; }
img { border: 1px solid #ddd; }
</style></head><body>
""" + "\n".join(html_lines) + "\n</body></html>"

out_html = BASE_DIR / "STA281_Final_Report_With_Charts.html"
out_html.write_text(html, encoding="utf-8")
print("SUCCESS! Final HTML with embedded charts created:")
print(out_html)
print("Open in Chrome -> Ctrl+P -> Save as PDF -> replace old PDF.")