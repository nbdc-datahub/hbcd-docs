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

# FUNCTIONS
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

# Generate HTML tables 
def build_table(domain, rows):
    table_parts = []

    table_parts.append(f"\n### {html.escape(domain)}")
    table_parts.append("""
<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>
""")

    for table, summary_html, pr in rows:
        if str(pr) == "4":
            pr = "4.0"
        table_parts.append("<tr>")
        table_parts.append(f"<td>{html.escape(str(table))}</td>")
        table_parts.append(f"<td>{summary_html}</td>")
        table_parts.append(
            f"<td><span class='pill'>{html.escape(str(pr))}</span></td>"
        )
        table_parts.append("</tr>")
    table_parts.append("</tbody></table>")

    return "\n".join(table_parts)

# WORK
df = pd.read_csv(f"https://docs.google.com/spreadsheets/d/{sheet_id}/gviz/tq?tqx=out:csv&sheet={sheet_gid}&headers=1", dtype=str) 
df['PR'] = df['PR'].fillna('TBD')
for col in ['Domain', 'Table/Topic', 'Text']:
    df[col] = df[col].fillna('')
df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)

# CLEANUP - varies by release, for public documentation, also remove internal issues 
df = df[df['PR'] != release] 
df = df[df['Status on RTDs'] != 'Stuck/Excluded'] 
df = df[~df['Public or Internal RTDs'].str.contains('internal', na=False)]

# Sort alphabetically by table/topic
df = df.sort_values(by=['Table/Topic'])

# Build grouped structure (by domain only)
grouped_by_domain = {}

for _, row in df.iterrows():
    domain = row["Domain"]
    table = row["Table/Topic"]
    summary_md = row["Text"]
    pr = row["PR"]

    # Convert Markdown → HTML & strip outer <p>
    summary_html = markdown.markdown(
        summary_md,
        extensions=["extra", "sane_lists"]
    )
    summary_html = re.sub(r'^<p>(.*)</p>$', r'\1', summary_html, flags=re.DOTALL)

    grouped_by_domain.setdefault(domain, []).append(
        (table, summary_html, pr)
    )

def build_combined_tables():
    tables = []

    for domain in sorted(grouped_by_domain.keys()):
        rows = grouped_by_domain[domain]
        tables.append(build_table(domain, rows))

    return "\n\n".join(tables)

# Make table and insert into markdown
combined_tables_html_int = build_combined_tables()
insert_into_markdown(ISSUES_MD, combined_tables_html_int)


# df.to_csv("debug.tsv", index=False)
