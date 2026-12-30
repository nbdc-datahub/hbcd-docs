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
ISSUES_MD = "../docs/changelog/issues-updates.md"

# Icons by sheet "Type" (matches legend in issues-updates.md)
TYPE_ICONS = {
    "known_issue": '<i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span>',
    "pending_update": '<i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span>',
}

# FUNCTIONS
def pill_slug(value):
    # e.g. "3.1" -> "3-1", "TBD" -> "tbd" (used for per-value pill colors)
    return re.sub(r'[^a-z0-9]+', '-', str(value).lower()).strip('-')

def insert_into_markdown(md_path, combined_html):
    START_MARKER = "<!-- BEGIN KNOWN_ISSUES_TABLE -->"
    END_MARKER = "<!-- END KNOWN_ISSUES_TABLE -->"

    with open(md_path, "r", encoding="utf-8") as f:
        content = f.read()

    start_index = content.find(START_MARKER)
    end_index = content.find(END_MARKER)
    if start_index == -1 or end_index == -1:
        raise SystemExit(f"Markers not found in {md_path}")
    end_index += len(END_MARKER)

    new_content = (
        content[:start_index]
        + START_MARKER
        + combined_html
        + END_MARKER
        + content[end_index:]
    )
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Known issues table successfully updated.")

# Generate one HTML table; each domain is a shaded group-header row
def build_table(grouped):
    parts = ["""
<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>"""]

    for domain in sorted(grouped.keys()):
        d = html.escape(domain, quote=True)
        parts.append(
            f'<tr class="domain-row" data-domain="{d}">'
            f'<td colspan="3">{html.escape(domain)} <span class="domain-count"></span></td></tr>'
        )
        for table, summary_html, pr, issue_type in grouped[domain]:
            if str(pr) == "4":
                pr = "4.0"
            icon = TYPE_ICONS.get(issue_type, '')
            parts.append(f'<tr data-type="{html.escape(str(issue_type))}" data-domain="{d}">')
            parts.append(f"<td>{icon} {html.escape(str(table))}</td>")
            parts.append(f"<td>{summary_html}</td>")
            parts.append(
                f"<td><span class='pill pill-{pill_slug(pr)}'>{html.escape(str(pr))}</span></td>"
            )
            parts.append("</tr>")
    parts.append("</tbody></table>")
    return "\n".join(parts)

# WORK
df = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet_gid}&headers=1", dtype=str) 
df['PR'] = df['PR'].fillna('TBD')
for col in ['Domain', 'Table/Topic', 'Text', 'Type']:
    df[col] = df[col].fillna('')
df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# CLEANUP - varies by release, for public documentation, also remove internal issues 
df = df[df['PR'] != release] 
df = df[df['Status on RTDs'] != 'Stuck'] 
df = df[df['Status on RTDs'] != 'Exclude'] 
df = df[~df['Public or Internal RTDs'].str.contains('internal', na=False, case=False)]

# Sort alphabetically by table/topic
df = df.sort_values(by=['Table/Topic'])

# Build grouped structure (by domain only)
grouped_by_domain = {}

for _, row in df.iterrows():
    domain = row["Domain"]
    table = row["Table/Topic"]
    summary_md = row["Text"]
    pr = row["PR"]
    issue_type = row["Type"]

    # Convert Markdown → HTML & strip outer <p>
    summary_html = markdown.markdown(
        summary_md,
        extensions=["extra", "sane_lists"]
    )
    summary_html = re.sub(r'^<p>(.*)</p>$', r'\1', summary_html, flags=re.DOTALL)

    grouped_by_domain.setdefault(domain, []).append(
        (table, summary_html, pr, issue_type)
    )

# Make table and insert into markdown
combined_tables_html_int = build_table(grouped_by_domain)
insert_into_markdown(ISSUES_MD, combined_tables_html_int)


# df.to_csv("debug.tsv", index=False)
