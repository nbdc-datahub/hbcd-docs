<style>
  /* Known Issues tables */
.compact-table-no-vertical-lines {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
}
/* Consistent column widths across every section */
.compact-table-no-vertical-lines th:nth-child(1),
.compact-table-no-vertical-lines td:nth-child(1) {
  width: 15%;
}
.compact-table-no-vertical-lines th:nth-child(2),
.compact-table-no-vertical-lines td:nth-child(2) {
  width: 80%;
}
.compact-table-no-vertical-lines th:nth-child(3),
.compact-table-no-vertical-lines td:nth-child(3) {
  width: 5%;
  text-align: center;
}
/* Keep long content from forcing columns wider */
.compact-table-no-vertical-lines th,
.compact-table-no-vertical-lines td {
  box-sizing: border-box;
  vertical-align: top;
}
/* Let long code/field names wrap rather than expanding the table */
.compact-table-no-vertical-lines code {
  overflow-wrap: anywhere;
  word-break: break-word;
}
/* Keep target pills visually centered */
.compact-table-no-vertical-lines td:last-child {
  text-align: center;
  white-space: nowrap;
}
/* KNOWN ISSUES FILTER */
.archive-controls {
  margin: 1.5rem 0 1rem;
  padding: 1rem 1.1rem;
  border: 1px solid #ddd;
  border-radius: 8px;
  background: #f8f9fa;
}
.archive-controls-row {
  display: flex;
  flex-wrap: wrap;
  gap: 0.6rem;
  align-items: center;
}
.archive-search {
  flex: 1 1 280px;
  min-width: 220px;
}

.archive-controls input,
.archive-controls select,
.archive-controls button {
  box-sizing: border-box;
  height: 38px;
  border: 1px solid #cfd4da;
  border-radius: 5px;
  background: white;
  padding: 0 0.75rem;
  font: inherit;
  font-size: 0.9rem;
}

.archive-controls input:focus,
.archive-controls select:focus,
.archive-controls button:focus {
  outline: 2px solid rgba(25, 155, 214, 0.25);
  border-color: #199bd6;
}
.archive-controls button {
  cursor: pointer;
  font-weight: 600;
}
.archive-controls button:hover {
  background: #f1f3f5;
}
.archive-status {
  margin-top: 0.65rem;
  font-size: 0.85rem;
  color: #666;
}
.archive-empty {
  display: none;
  padding: 2rem 1rem;
  text-align: center;
  color: #777;
  font-size: 0.95rem;
}

@media (max-width: 700px) {
  .archive-controls-row {
    align-items: stretch;
  }
  .archive-controls input,
  .archive-controls select,
  .archive-controls button {
    width: 100%;
  }

  .archive-search {
    flex-basis: 100%;
  }
}
</style>

# Known Issues & Pending Updates 

The tables below summarize known issues affecting the current data release and pending updates across study instruments. Entries are organized by domain and include the expected release in which each fix or update will be implemented. This page is updated regularly as new issues are reported. 

<p>
<div class="banner">
<span class="emoji"><i class="fa-regular fa-lightbulb"></i></span>
<span class="text">Report issues via the <a href="https://nbdc-datashare.lassoinformatics.com/help-center">Help Center in the NBDC Data Access Platform</a> (<a href="https://nbdc.lassoinformatics.com/issue-tracker">see instructions</a>).</span>
</div>
</p>

---
<!-- <p style="font-size: 1.2em; color: #555; text-align: center; line-height: 2;">
<i class="fas fa-bug" style="color: #f97316; font-size: 1em;"></i> = Known Issue &nbsp;&nbsp;&nbsp;
<i class="fa-solid fa-rotate" style="color: #199bd6; font-size: 1em;"></i> = Pending Update
</p> -->

<div class="archive-controls">
  <div class="archive-controls-row">
    <input
      id="ki-search"
      class="archive-search"
      type="search"
      placeholder="Search table/topic or summary...">
    <select id="ki-domain">
      <option value="">All domains</option>
    </select>
    <select id="ki-target">
      <option value="">All targets</option>
    </select>
    <button id="ki-reset" type="button">Clear filters</button>
  </div>
  <div id="ki-status" class="archive-status"></div>
</div>

<div id="ki-empty" class="archive-empty">No matching issues or updates found.</div>

<!-- BEGIN KNOWN_ISSUES_TABLE -->
### Administrative

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Study Navigator</td>
<td>Make age-related variables more user-friendly (anchoring to EDD makes them difficult to interpret and potentially inaccurate).</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### All Data

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Instruction</td>
<td>The 'instruction' data dictionary element is currently blank.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Language field</td>
<td>Back-populate <code>Language</code> field with default value of <code>English</code> for instances administered prior to 2026-10-31 (leadership approval required).</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Sequence Field</td>
<td>The currently included Sequence field is blank across all instruments and will be removed.</td>
<td><span class='pill'>4.0</span></td>
</tr>
<tr>
<td>Sibling cohort</td>
<td>Family-level (i.e., non-child-specific) instrument fields are currently populated only for the Main Child, not sibling records (e.g., HBCD Multiple Birth – Sibling). Until resolved, users should obtain family-level values for sibling participants from the corresponding Main Child record. See the participant ID mapping in the <a href="https://hbcd-docs-private.lassoinformatics.com/#download">HBCD Private Release Notes</a>.</td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table>


### Behavior &amp; Child-Caregiver Interaction

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>ECHO</td>
<td>Addition of the Early Child Care and Education</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>ERICA</td>
<td>A subset of participant data present in 2.1 are missing from release 3.0: ERICA Codes (3-9M) n=51; ERICA Codes (3-9M)-Reliability n=66.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>MAPS-EASI</td>
<td>Addition of "impaired irritability" indicator/scoring.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>MAPS-TL (Tod)</td>
<td>Correction of <code>mh_cg_mapstl__tod_036</code> data dictionary description to: "Have a “short fuse” (become angry quickly)”.</td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table>


### Biospecimens &amp; Omics

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Nails</td>
<td>Update ethanol coding to discriminate 'Screen negative' from QNS <em>(Workgroup)</em>.</td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table>


### EEG

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Age fields</td>
<td>Chronological and adjusted age fall outside of 3-9 months in N=74 V03 sessions (site entry errors); exclude age values prior to analysis.</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### HBCD General

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Static Participant Information</td>
<td>Add ADI (<code>adi_national_prcn</code>) (currently missing source data).</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>TLFB</td>
<td>PNR data were incorrectly reported using TLFB versions 1/2 and will be updated to <a href="https://docs.hbcdstudy.org/latest/instruments/pregexp/su/tlfb/#v3">version 3 specific to PNR</a></td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Visit Info</td>
<td>Harmonize participant status and withdrawal fields</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### Imaging

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>BME-X</td>
<td>Provide BME-X outputs for all available T1w/T2w images regardless of raw data QC (release currently only includes outputs for passing scans).</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Cook&#x27;s Distance</td>
<td>Addition Cook's distance values computed for fMRI.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Excluded data</td>
<td>A subset of MRI data was excluded from release 3.0 due to source data errors, including: 84 sessions associated with visits that were never marked <code>LaunchPad Complete</code>; 7 sessions with MRI scan session forms marked complete with no data entered; and 3 functional runs from a single participant’s V06 visit that were mislabeled.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Raw QC Metrics</td>
<td>Raw MR data QC metrics provided in the raw BIDS SCANS TSV files will be combined into a single table across participants/sessions.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>ReproTM</td>
<td>Addition of individual functional network maps generated with template matching via ReproTM pipeline.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Run ID</td>
<td>The <code>run-{X}</code> field may not reflect chronological acquisition order. While this affects both <strong>raw BIDS and derivatives</strong>, data remain internally consistent (i.e. run IDs match between raw and processed datasets).</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Scan Summary</td>
<td>Ensure that all variable descriptions in DD provide contextual information.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>T1w/T2w</td>
<td>Provide information on whether a T1w, T2w, or both T1w and T2w were used for MRI processing in tabulated form.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>dMRI metadata</td>
<td><code>LargeDelta</code> and <code>SmallDelta</code> in the sidecars currently are set to vendor-specific values (which aren't always correct because the models have their own values) and will be updated to reflect accurate values.</td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table>


### Neurocognition &amp; Language

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Bayley</td>
<td>Remove invalid scores of <code>-9999</code>; until resolved, users should remove this participant data prior to analysis.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Deferred Imitation</td>
<td>Some instances appear as ‘Complete/All’, but contain no data. Under review to address for 3.1.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Deferred Imitation</td>
<td>Fields <code>fev2_007</code> and <code>sev_007</code> were added on October 23, 2025, after data collection had begun. As a result, unchecked checkboxes were not captured in the data. The Shadow Matrix will be updated to include the note "Field not available at time of administration" when the form is marked "Complete/All," was administered before October 23, 2025, and the field is blank.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>MLDS</td>
<td>Total non-parental hours/week (<code>ncl_ch_mlds_arr_hr_wk</code>) includes implausible values due to data entry errors. Exclude values &gt;168 hours from analysis.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>VABS</td>
<td>Include item-level data/scores.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>VIA</td>
<td>Correct shadow matrix (all values currently null).</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### Novel Tech &amp; Wearable Sensors

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>GABI</td>
<td>Change <code>nt_pa_gabi_rcpt</code> to <code>nt_ch_gabi_rcpt</code> to accurately label source/respondent.</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### Physical Health

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>Anthropometrics</td>
<td>Adjusted age contains N=303 "unknown missing" values that are also missing 'Date of Administration'.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Anthropometrics</td>
<td>Add sex-specific birth weight to <code>ph_ch_anthro</code> (see <a href="https://docs.hbcdstudy.org/latest/instruments/physhealth/growth/#warning">Sex-Specific Birthweight for GA</a>).</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>BISQ-SF</td>
<td>Add Infant Sleep (IS) sub-scale score to <code>ph_cg_bisq</code>.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Vision Screener</td>
<td>Add more fields to <code>ph_ch_vs</code> (current release only includes completion status and overall screening results).</td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table>


### Pregnancy &amp; Environmental Exposure

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>ASSIST V1</td>
<td>Change data type for fields <code>pre_during__use__amount_{002 - 009}</code> from categorical to numeric.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>Healthv2 Preg</td>
<td>Note that items about aspirin use (<code>pex_bm_healthv2_preg__exp__pnv_{011|012}</code>) are largely blank.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>Healthv2 Preg</td>
<td>The field for the date when PNV was stopped (<code>pex_bm_healthv2_preg__exp__pnv_007__01</code>) is blank, despite participants having reported stopping.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>LMP Calculation</td>
<td>Review calculation of LMP and pregnancy recognition: using gestational weeks results in values that are too early.</td>
<td><span class='pill'>3.1</span></td>
</tr>
<tr>
<td>PEX Health</td>
<td>ICD codes for the <code>pex_bm_health*</code> tables are inconsistently provided, sometimes missing corresponding names/labels. For example, medication names are present for the <em>Health V1- Medications</em>, while the <em>Health V2- Pregnancy</em> instrument only has medication codes without corresponding labels. Until resolved, users can use external packages to merge ICD labels if needed: <a href="https://www.stata.com/features/overview/icd/">Stata</a>, <a href="https://hcup-us.ahrq.gov/toolssoftware/ccsr/dxccsr.jsp">SAS</a>, <a href="https://www.rdocumentation.org/packages/icd/versions/3.3">R</a></td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### Social &amp; Environmental Determinants

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td>HOME-21</td>
<td>The physical discipline frequency item (<code>sed_cg_home_it_008</code>) skips Data Dictionary level 2. This does not impact scoring, but will be adjusted in the future for standardization.</td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td>TIC</td>
<td>Add Transition in Care flags.</td>
<td><span class='pill'>3.1</span></td>
</tr>
</tbody></table>


### UNSURE

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>

<tr>
<td></td>
<td></td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td></td>
<td></td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td></td>
<td></td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td></td>
<td></td>
<td><span class='pill'>TBD</span></td>
</tr>
<tr>
<td></td>
<td></td>
<td><span class='pill'>TBD</span></td>
</tr>
</tbody></table><!-- END KNOWN_ISSUES_TABLE -->

<script>
document.addEventListener("DOMContentLoaded", function () {
  const container = document.querySelector(".wy-nav-content") || document.body;

  const searchInput = document.getElementById("ki-search");
  const domainSelect = document.getElementById("ki-domain");
  const targetSelect = document.getElementById("ki-target");
  const resetButton = document.getElementById("ki-reset");
  const status = document.getElementById("ki-status");
  const emptyMessage = document.getElementById("ki-empty");

  if (!searchInput) return;

  // Each domain section is an <h3> heading immediately followed (in document
  // order) by its known-issues table.
  const sections = Array.from(container.querySelectorAll("h3"))
    .map(heading => {
      let table = heading.nextElementSibling;
      while (table && table.tagName !== "TABLE") {
        table = table.nextElementSibling;
      }
      const clone = heading.cloneNode(true);
      clone.querySelectorAll(".headerlink").forEach(link => link.remove());
      return { heading, table, domain: clone.textContent.trim() };
    })
    .filter(section => section.table && section.table.classList.contains("compact-table-no-vertical-lines"));

  sections.forEach(section => {
    domainSelect.add(new Option(section.domain, section.domain));
  });

  const targets = new Set();
  sections.forEach(section => {
    section.table.querySelectorAll("tbody tr").forEach(row => {
      const value = row.cells[2]?.textContent.trim();
      if (value) targets.add(value);
    });
  });

  Array.from(targets)
    .sort((a, b) => {
      const numA = parseFloat(a.replace(/^R/i, ""));
      const numB = parseFloat(b.replace(/^R/i, ""));
      if (!Number.isNaN(numA) && !Number.isNaN(numB) && a.toUpperCase() !== "TBD" && b.toUpperCase() !== "TBD") {
        return numA - numB;
      }
      return a.localeCompare(b, undefined, { numeric: true, sensitivity: "base" });
    })
    .forEach(value => targetSelect.add(new Option(value, value)));

  function normalize(value) {
    return value.toLowerCase().replace(/\s+/g, " ").trim();
  }

  function applyFilters() {
    const search = normalize(searchInput.value);
    const domain = domainSelect.value;
    const target = targetSelect.value;

    let totalVisible = 0;
    let sectionsVisible = 0;

    sections.forEach(section => {
      if (domain && section.domain !== domain) {
        section.heading.style.display = "none";
        section.table.style.display = "none";
        return;
      }

      let visibleInSection = 0;

      section.table.querySelectorAll("tbody tr").forEach(row => {
        const topicValue = row.cells[0]?.textContent.trim() || "";
        const summaryValue = row.cells[1]?.textContent.trim() || "";
        const targetValue = row.cells[2]?.textContent.trim() || "";

        const matchesSearch =
          !search ||
          normalize(topicValue).includes(search) ||
          normalize(summaryValue).includes(search) ||
          normalize(section.domain).includes(search);

        const matchesTarget = !target || targetValue === target;

        const show = matchesSearch && matchesTarget;
        row.style.display = show ? "" : "none";
        if (show) visibleInSection++;
      });

      const showSection = visibleInSection > 0;
      section.heading.style.display = showSection ? "" : "none";
      section.table.style.display = showSection ? "" : "none";

      if (showSection) sectionsVisible++;
      totalVisible += visibleInSection;
    });

    status.textContent =
      `Showing ${totalVisible} item${totalVisible === 1 ? "" : "s"} across ${sectionsVisible} domain${sectionsVisible === 1 ? "" : "s"}.`;
    emptyMessage.style.display = totalVisible === 0 ? "block" : "none";
  }

  [searchInput, domainSelect, targetSelect].forEach(control => {
    control.addEventListener("input", applyFilters);
    control.addEventListener("change", applyFilters);
  });

  resetButton.addEventListener("click", function () {
    searchInput.value = "";
    domainSelect.value = "";
    targetSelect.value = "";
    applyFilters();
  });

  applyFilters();
});
</script>