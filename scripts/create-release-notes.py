# sort by PR only
# Sort within domain by Target PR then Table/Topic

import html
import os
import markdown
import pandas as pd
import re

os.chdir(os.path.dirname(os.path.abspath(__file__)))   

# HARDCODED
release="3"
sheet_id = "1P6QFJaZjb-F5roWkzQXkoGFW1E95t9rge6RfNmmKozc"
sheet_gid = "0"
# Standalone page linked from docs/changelog/release-notes.md
ISSUES_HTML = "../docs/changelog/resolved-issues.html"
PAGE_TITLE = "3.0 Resolved Known Issues & Updates"

# Icons by source-data Type (Font Awesome; also used for the page legend)
TYPE_ICONS = {
    "known_issue": '<i class="fas fa-bug" style="color: #f97316; font-size: 1em;" title="Resolved Known Issue"></i>',
    "pending_update": '<i class="fa-solid fa-rotate" style="color: #199bd6; font-size: 1em;" title="Data Enhancement"></i>',
}

# Filter controls for the standalone page (plain strings, not f-strings)
FILTER_CSS = """
.archive-controls { margin: 1.5rem 0 1rem; padding: 1rem 1.1rem; border: 1px solid #ddd; border-radius: 8px; background: #f8f9fa; }
.archive-controls-row { display: flex; flex-wrap: wrap; gap: 0.6rem; align-items: center; }
.archive-search { flex: 1 1 280px; min-width: 220px; }
.archive-controls input, .archive-controls select, .archive-controls button {
  box-sizing: border-box; height: 38px; border: 1px solid #cfd4da; border-radius: 5px;
  background: white; padding: 0 0.75rem; font: inherit; font-size: 0.9rem;
}
.archive-controls input:focus, .archive-controls select:focus, .archive-controls button:focus {
  outline: 2px solid rgba(25, 155, 214, 0.25); border-color: #199bd6;
}
.archive-controls button { cursor: pointer; font-weight: 600; }
.archive-controls button:hover { background: #f1f3f5; }
.compact-table-no-vertical-lines { width: 100%; table-layout: fixed; border-collapse: collapse; }
.compact-table-no-vertical-lines th, .compact-table-no-vertical-lines td { box-sizing: border-box; vertical-align: top; }
.compact-table-no-vertical-lines code { overflow-wrap: anywhere; word-break: break-word; }
.compact-table-no-vertical-lines tbody tr:not(.domain-row):hover { background-color: rgba(25, 155, 214, 0.08); }
.compact-table-no-vertical-lines tr.domain-row td {
  background-color: #e9eef3; font-weight: 700; font-size: 1.05em; text-align: left;
  white-space: normal; padding-top: 0.6em; padding-bottom: 0.6em;
}
.archive-status { margin-top: 0.65rem; font-size: 0.85rem; color: #666; }
.archive-empty { display: none; padding: 2rem 1rem; text-align: center; color: #777; font-size: 0.95rem; }
@media (max-width: 700px) {
  .archive-controls-row { align-items: stretch; }
  .archive-controls input, .archive-controls select, .archive-controls button { width: 100%; }
  .archive-search { flex-basis: 100%; }
}
"""

FILTER_HTML = """
<div class="archive-controls">
  <div class="archive-controls-row">
    <input id="ri-search" class="archive-search" type="search" placeholder="Search table/topic or summary...">
    <select id="ri-domain"><option value="">All domains</option></select>
    <select id="ri-type">
      <option value="">All types</option>
      <option value="known_issue">Resolved Known Issues</option>
      <option value="pending_update">Data Enhancements</option>
    </select>
    <button id="ri-reset" type="button">Clear filters</button>
  </div>
  <div id="ri-status" class="archive-status"></div>
</div>
<div id="ri-empty" class="archive-empty">No matching issues or updates found.</div>
"""

FILTER_JS = """
document.addEventListener("DOMContentLoaded", function () {
  const searchInput = document.getElementById("ri-search");
  const domainSelect = document.getElementById("ri-domain");
  const typeSelect = document.getElementById("ri-type");
  const resetButton = document.getElementById("ri-reset");
  const status = document.getElementById("ri-status");
  const emptyMessage = document.getElementById("ri-empty");

  // One table; each domain is a .domain-row followed by its item rows.
  const table = document.querySelector("table.compact-table-no-vertical-lines");
  const domainRows = Array.from(table.querySelectorAll("tr.domain-row"));
  const sections = domainRows.map(header => ({
    header,
    domain: header.dataset.domain,
    rows: Array.from(table.querySelectorAll("tbody tr:not(.domain-row)")).filter(r => r.dataset.domain === header.dataset.domain)
  }));

  sections.forEach(section => domainSelect.add(new Option(section.domain, section.domain)));

  function normalize(value) {
    return value.toLowerCase().replace(/\\s+/g, " ").trim();
  }

  function applyFilters() {
    const search = normalize(searchInput.value);
    const domain = domainSelect.value;
    const type = typeSelect.value;
    let totalVisible = 0;
    let sectionsVisible = 0;

    sections.forEach(section => {
      let visibleInSection = 0;
      section.rows.forEach(row => {
        const matchesDomain = !domain || section.domain === domain;
        const matchesType = !type || row.dataset.type === type;
        const matchesSearch = !search ||
          normalize(row.cells[0].textContent).includes(search) ||
          normalize(row.cells[1].textContent).includes(search) ||
          normalize(section.domain).includes(search);
        const show = matchesDomain && matchesType && matchesSearch;
        row.style.display = show ? "" : "none";
        if (show) visibleInSection++;
      });
      section.header.style.display = visibleInSection > 0 ? "" : "none";
      if (visibleInSection > 0) sectionsVisible++;
      totalVisible += visibleInSection;
    });
    table.style.display = totalVisible > 0 ? "" : "none";

    status.textContent = `Showing ${totalVisible} item${totalVisible === 1 ? "" : "s"} across ${sectionsVisible} domain${sectionsVisible === 1 ? "" : "s"}.`;
    emptyMessage.style.display = totalVisible === 0 ? "block" : "none";
  }

  [searchInput, domainSelect, typeSelect].forEach(control => {
    control.addEventListener("input", applyFilters);
    control.addEventListener("change", applyFilters);
  });
  resetButton.addEventListener("click", function () {
    searchInput.value = "";
    domainSelect.value = "";
    typeSelect.value = "";
    applyFilters();
  });
  applyFilters();
});
"""

# FUNCTIONS
def write_html_page(html_path, combined_html):
    legend = (
        '<p style="font-size: 1.1em; color: #555; text-align: center;">\n'
        f'{TYPE_ICONS["known_issue"]} = Resolved Known Issue &nbsp;&nbsp;&nbsp;\n'
        f'{TYPE_ICONS["pending_update"]} = Data Enhancement</p>'
    )
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(PAGE_TITLE)} | HBCD Data Release Docs</title>
<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0-beta3/css/all.min.css">
<link rel="stylesheet" href="../css/custom.css">
<link rel="stylesheet" href="../css/tables.css">
<style>body {{ max-width: 1000px; margin: 0 auto; padding: 1.5em; font-family: Lato, sans-serif; }}
{FILTER_CSS}</style>
</head>
<body>
<p><a href="release-notes/#30-resolved-known-issues-updates">&larr; Back to Release Notes</a></p>
<h1>{html.escape(PAGE_TITLE)}</h1>
{legend}
{FILTER_HTML}
{combined_html}
<script>{FILTER_JS}</script>
</body>
</html>
"""
    with open(html_path, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"Resolved issues page written to {html_path}.")

# Generate the domain header row and item rows for one domain
def build_domain_rows(domain, rows):
    d = html.escape(domain)
    parts = [f'<tr class="domain-row" data-domain="{d}"><td colspan="2">{d}</td></tr>']
    for table, summary_html, item_type in rows:
        icon = TYPE_ICONS.get(item_type, "")
        icon_prefix = f"{icon} " if icon else ""
        parts.append(f'<tr data-type="{html.escape(item_type)}" data-domain="{d}">')
        parts.append(f"<td>{icon_prefix}{html.escape(str(table))}</td>")
        parts.append(f"<td>{summary_html}</td>")
        parts.append("</tr>")
    return "\n".join(parts)

# WORK
df = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet_gid}&headers=1", dtype=str) 

# Replace Text with value from column Text-Resolved if present
if "Text-Resolved" in df.columns:
    resolved = df["Text-Resolved"].fillna("").str.strip()
    df.loc[resolved.ne(""), "Text"] = resolved[resolved.ne("")]
df = df.fillna('TBD')
df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# CLEANUP - varies by release
df = df[df['PR'] == release] 
df = df[df['Status on RTDs'] != 'Stuck'] 
df = df[df['Status on RTDs'] != 'Exclude'] 
df = df[df['Public or Internal RTDs'].str.contains('Both')]

# Sort by (1) domain, (2) table/topic
df = df.sort_values(by=['Domain', 'Table/Topic'])

# Build grouped structure (by domain only)
grouped_by_domain = {}

for _, row in df.iterrows():
    domain = row["Domain"]
    table = row["Table/Topic"]
    summary_md = row["Text"]
    item_type = str(row.get("Type", "")).strip().lower()

    # Convert Markdown → HTML & strip outer <p>
    summary_html = markdown.markdown(
        summary_md,
        extensions=["extra", "sane_lists"]
    )
    summary_html = re.sub(r'^<p>(.*)</p>$', r'\1', summary_html, flags=re.DOTALL)

    grouped_by_domain.setdefault(domain, []).append(
        (table, summary_html, item_type)
    )

# Build one table with domains as separate rows
def build_combined_tables():
    body = "\n".join(
        build_domain_rows(domain, grouped_by_domain[domain])
        for domain in sorted(grouped_by_domain.keys())
    )
    return f"""<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>
{body}
</tbody></table>"""

# Make tables and write standalone HTML page
combined_tables_html_int = build_combined_tables()
write_html_page(ISSUES_HTML, combined_tables_html_int)

