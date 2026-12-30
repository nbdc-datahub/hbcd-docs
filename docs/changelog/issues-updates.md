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
  width: 20%;
}
.compact-table-no-vertical-lines th:nth-child(2),
.compact-table-no-vertical-lines td:nth-child(2) {
  width: 72%;
}
.compact-table-no-vertical-lines th:nth-child(3),
.compact-table-no-vertical-lines td:nth-child(3) {
  width: 8%;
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
/* Zebra striping + row hover for easier scanning */
.compact-table-no-vertical-lines tbody tr:not(.domain-row):hover {
  background-color: rgba(25, 155, 214, 0.08);
}
/* Screen-reader-only text (type labels for the icons) */
.sr-only {
  position: absolute;
  width: 1px;
  height: 1px;
  padding: 0;
  margin: -1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
  border: 0;
}
/* Hide this page's headers from the sidebar nav (page-scoped: only the current page's link has href="#") */
.wy-menu-vertical a.current[href="#"] + ul {
  display: none;
}
/* Target pills colored by value (fallback grey comes from .pill) */
.pill-tbd { background-color: #8a8f98; }
.pill-3-1 { background-color: #199bd6; }
.pill-4-0 { background-color: #7b4fb8; }
/* Domain group-header rows */
.compact-table-no-vertical-lines tr.domain-row td {
  background-color: #e9eef3;
  font-weight: 700;
  font-size: 1.05em;
  text-align: left;
  white-space: normal;
  padding-top: 0.6em;
  padding-bottom: 0.6em;
}
/* Per-domain item counts */
.domain-count {
  margin-left: 0.4em;
  font-size: 0.7em;
  font-weight: 400;
  color: #777;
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
  flex-wrap: nowrap;
  gap: 0.6rem;
  align-items: center;
}
.archive-search {
  flex: 1 1 160px;
  min-width: 120px;
}
.archive-controls select {
  flex: 0 1 auto;
  min-width: 0;
  max-width: 200px;
}
.archive-controls button {
  flex: 0 0 auto;
  white-space: nowrap;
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
    flex-wrap: wrap;
    align-items: stretch;
  }
  .archive-controls select {
    max-width: none;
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

<i class="fas fa-bug" style="color: #f97316; font-size: 1em;" title="Resolved Known Issue"></i> = Known Issue &nbsp;&nbsp;&nbsp;
<i class="fa-solid fa-rotate" style="color: #199bd6; font-size: 1em;" title="Data Enhancement"></i> = Planned Data Enhancement</p>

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
    <select id="ki-type">
      <option value="">All types</option>
      <option value="known_issue">Known issues</option>
      <option value="pending_update">Planned data enhancements</option>
    </select>
    <button id="ki-reset" type="button">Clear filters</button>
  </div>
  <div id="ki-status" class="archive-status"></div>
</div>

<div id="ki-empty" class="archive-empty">No matching issues or updates found.</div>

<!-- BEGIN KNOWN_ISSUES_TABLE -->
<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th><th>Target</th></tr>
</thead>
<tbody>
<tr class="domain-row" data-domain="All Data"><td colspan="3">All Data <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="All Data">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Instruction</td>
<td>The 'instruction' data dictionary element is currently blank.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="All Data">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Sequence&#x27;</td>
<td>The Sequence field is blank across all instruments and will be removed.</td>
<td><span class='pill pill-4-0'>4.0</span></td>
</tr>
<tr data-type="pending_update" data-domain="All Data">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Siblings</td>
<td>Family-level (i.e., non-child-specific) instrument fields are currently populated only for the Main Child, not sibling records (e.g., HBCD Multiple Birth – Sibling). Until resolved, users should obtain family-level values for sibling participants from the corresponding Main Child record. See the participant ID mapping in the <a href="https://hbcd-docs-private.lassoinformatics.com/#download">HBCD Private Release Notes</a>.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr class="domain-row" data-domain="Behavior &amp; Child-Caregiver Interaction"><td colspan="3">Behavior &amp; Child-Caregiver Interaction <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Behavior &amp; Child-Caregiver Interaction">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> MAPS-EASI</td>
<td>Addition of "impaired irritability" indicator/scoring.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="Behavior &amp; Child-Caregiver Interaction">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> MAPS-TL</td>
<td>Correction of <code>mh_cg_mapstl__tod_036</code> data dictionary description to: "Have a “short fuse” (become angry quickly)”.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr class="domain-row" data-domain="EEG"><td colspan="3">EEG <span class="domain-count"></span></td></tr>
<tr data-type="known_issue" data-domain="EEG">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Age fields</td>
<td>Chronological and adjusted age fall outside of 3-9 months in N=74 V03 sessions (site entry errors); exclude age values prior to analysis.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr class="domain-row" data-domain="HBCD General"><td colspan="3">HBCD General <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="HBCD General">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> TIC Flag</td>
<td>Add Transition in Care flags.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="HBCD General">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> TLFB</td>
<td>PNR data were incorrectly reported using TLFB versions 1/2 and will be updated to <a href="https://docs.hbcdstudy.org/latest/instruments/pregexp/su/tlfb/#v3">version 3 specific to PNR</a></td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="HBCD General">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Visit Info</td>
<td>Harmonize participant status and withdrawal fields</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr class="domain-row" data-domain="Imaging"><td colspan="3">Imaging <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> BME-X</td>
<td>Provide BME-X outputs for all available T1w/T2w images regardless of raw data QC (release currently only includes outputs for passing scans).</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Cook&#x27;s Distance</td>
<td>Addition Cook's distance values computed for fMRI.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="Imaging">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Excluded data</td>
<td>A subset of MRI data was excluded from release 3.0 due to source data errors, including: 84 sessions associated with visits that were never marked <code>LaunchPad Complete</code>; 7 sessions with MRI scan session forms marked complete with no data entered; and 3 functional runs from a single participant’s V06 visit that were mislabeled.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> MRI Data Summary Form</td>
<td>Fix incorrect and missing descriptions in Data Dictionary (e.g., descriptions for <code>005_1-40</code> and <code>011_1-2</code> should be <code>Sequence# Time Interrupted?</code> and <code>Image Acquired Checkbox</code>, respectively).</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Raw QC Metrics</td>
<td>Raw MR data QC metrics provided in the raw BIDS SCANS TSV files will be combined into a single table across participants/sessions.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> ReproTM</td>
<td>Addition of individual functional network maps generated with template matching via ReproTM pipeline.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Imaging">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Run ID</td>
<td>The <code>run-{X}</code> field may not reflect chronological acquisition order. While this affects both <strong>raw BIDS and derivatives</strong>, data remain internally consistent (i.e. run IDs match between raw and processed datasets).</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Imaging">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> T1w/T2w</td>
<td>Provide information on whether a T1w, T2w, or both T1w and T2w were used for MRI processing in tabulated form.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Imaging">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> dMRI metadata</td>
<td><code>LargeDelta</code> and <code>SmallDelta</code> in the sidecars currently are set to vendor-specific values (which aren't always correct because the models have their own values) and will be updated to reflect accurate values.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr class="domain-row" data-domain="Neurocognition &amp; Language"><td colspan="3">Neurocognition &amp; Language <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Neurocognition &amp; Language">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> BTB</td>
<td>BTB variable names will be shorted to fewer than 64 characters to prevent data upload issues in certain statistical software environments.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="Neurocognition &amp; Language">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Bayley</td>
<td>Remove invalid scores of <code>-9999</code>; until resolved, users should remove this participant data prior to analysis.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Neurocognition &amp; Language">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> MLDS</td>
<td>Total non-parental hours/week (<code>ncl_ch_mlds_arr_hr_wk</code>) includes implausible values due to data entry errors. Exclude values &gt;168 hours from analysis.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Neurocognition &amp; Language">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> VABS</td>
<td>Include item-level data/scores.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Neurocognition &amp; Language">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> VIA</td>
<td>The shadow matrix is currently blank and will be populated in a future release.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr class="domain-row" data-domain="Novel Tech &amp; Wearable Sensors"><td colspan="3">Novel Tech &amp; Wearable Sensors <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Novel Tech &amp; Wearable Sensors">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> GABI</td>
<td>Change <code>nt_pa_gabi_rcpt</code> to <code>nt_ch_gabi_rcpt</code> to accurately label source/respondent.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr class="domain-row" data-domain="Physical Health"><td colspan="3">Physical Health <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Physical Health">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Anthropometrics</td>
<td>Add sex-specific birth weight to <code>ph_ch_anthro</code> (see <a href="https://docs.hbcdstudy.org/latest/instruments/physhealth/growth/#warning">Sex-Specific Birthweight for GA</a>).</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Physical Health">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Anthropometrics</td>
<td>Adjusted age contains N=303 "unknown missing" values that are also missing 'Date of Administration'.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Physical Health">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> BISQ-SF</td>
<td>Add Infant Sleep (IS) sub-scale score to <code>ph_cg_bisq</code>.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Physical Health">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Nutrition</td>
<td>Convert <code>ph_cg_inq_002__01</code> field values to use a single consistent unit for time (weeks or months).</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Physical Health">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> Vision Screener</td>
<td>Add more fields to <code>ph_ch_vs</code> beyond completion status and overall results.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr class="domain-row" data-domain="Pregnancy &amp; Environmental Exposure"><td colspan="3">Pregnancy &amp; Environmental Exposure <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> APA 1/2</td>
<td>Repetitive Behavior is missing all total scores even though there are item-level data.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> ASSIST V1</td>
<td>Change data type for fields <code>pre_during__use__amount_{002 - 009}</code> from categorical to numeric.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> EPDS</td>
<td>One or two records per visit are missing total scores despite having sufficient item-level data to calculate them.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Healthv2 Preg</td>
<td>Note that items about aspirin use (<code>pex_bm_healthv2_preg__exp__pnv_{011|012}</code>) are largely blank.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="known_issue" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> Healthv2 Preg</td>
<td>The field for the date when PNV was stopped (<code>pex_bm_healthv2_preg__exp__pnv_007__01</code>) is blank, despite participants having reported stopping.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr data-type="pending_update" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> LMP Calculation</td>
<td>Review calculation of LMP and pregnancy recognition: using gestational weeks results in values that are too early.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> PEX Health</td>
<td>ICD codes for the <code>pex_bm_health*</code> tables are inconsistently provided, sometimes missing corresponding names/labels. For example, medication names are present for the <em>Health V1- Medications</em>, while the <em>Health V2- Pregnancy</em> instrument only has medication codes without corresponding labels. Until resolved, users can use external packages to merge ICD labels if needed: <a href="https://www.stata.com/features/overview/icd/">Stata</a>, <a href="https://hcup-us.ahrq.gov/toolssoftware/ccsr/dxccsr.jsp">SAS</a>, <a href="https://www.rdocumentation.org/packages/icd/versions/3.3">R</a></td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="known_issue" data-domain="Pregnancy &amp; Environmental Exposure">
<td><i class="fas fa-bug" aria-hidden="true" style="color: #f97316; font-size: 1em;" title="Known Issue"></i><span class="sr-only">Known issue: </span> TLFB</td>
<td>Select participants (N=8) were recruited postnatally, but not administered the V1 portion of the TLFB. When this was recognized, the participants were administered the TLFB at the next in-person visit, resulting in a longer recall period than specified in the protocol.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
<tr class="domain-row" data-domain="Social &amp; Environmental Determinants"><td colspan="3">Social &amp; Environmental Determinants <span class="domain-count"></span></td></tr>
<tr data-type="pending_update" data-domain="Social &amp; Environmental Determinants">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> GLED</td>
<td>Addition of Geocoded Linkage from Home and Work Addresses.</td>
<td><span class='pill pill-3-1'>3.1</span></td>
</tr>
<tr data-type="pending_update" data-domain="Social &amp; Environmental Determinants">
<td><i class="fa-solid fa-rotate" aria-hidden="true" style="color: #199bd6; font-size: 1em;" title="Planned Data Enhancement"></i><span class="sr-only">Planned data enhancement: </span> HOME-21</td>
<td>The physical discipline frequency item (<code>sed_cg_home_it_008</code>) skips Data Dictionary level 2. This does not impact scoring, but will be adjusted in the future for standardization.</td>
<td><span class='pill pill-tbd'>TBD</span></td>
</tr>
</tbody></table><!-- END KNOWN_ISSUES_TABLE -->

<script>
document.addEventListener("DOMContentLoaded", function () {
  const container = document.querySelector(".wy-nav-content") || document.body;

  const searchInput = document.getElementById("ki-search");
  const domainSelect = document.getElementById("ki-domain");
  const typeSelect = document.getElementById("ki-type");
  const resetButton = document.getElementById("ki-reset");
  const status = document.getElementById("ki-status");
  const emptyMessage = document.getElementById("ki-empty");

  if (!searchInput) return;

  const table = document.querySelector("table.compact-table-no-vertical-lines");
  if (!table) return;

  // Rows are grouped by domain: a .domain-row header followed by its item rows.
  const domainRows = Array.from(table.querySelectorAll("tr.domain-row"));
  const itemRows = Array.from(table.querySelectorAll("tbody tr:not(.domain-row)"));
  const domains = domainRows.map(r => r.dataset.domain);
  domains.forEach(d => domainSelect.add(new Option(d, d)));

  function normalize(value) {
    return value.toLowerCase().replace(/\s+/g, " ").trim();
  }

  function applyFilters() {
    const search = normalize(searchInput.value);
    const domain = domainSelect.value;
    const type = typeSelect.value;

    const counts = {};
    let totalVisible = 0;

    itemRows.forEach(row => {
      const topicValue = row.cells[0]?.textContent.trim() || "";
      const summaryValue = row.cells[1]?.textContent.trim() || "";

      const matchesDomain = !domain || row.dataset.domain === domain;
      const matchesType = !type || row.dataset.type === type;
      const matchesSearch =
        !search ||
        normalize(topicValue).includes(search) ||
        normalize(summaryValue).includes(search) ||
        normalize(row.dataset.domain).includes(search);

      const show = matchesDomain && matchesType && matchesSearch;
      row.style.display = show ? "" : "none";
      if (show) {
        counts[row.dataset.domain] = (counts[row.dataset.domain] || 0) + 1;
        totalVisible++;
      }
    });

    let sectionsVisible = 0;
    domainRows.forEach(row => {
      const n = counts[row.dataset.domain] || 0;
      row.style.display = n > 0 ? "" : "none";
      row.querySelector(".domain-count").textContent = `(${n})`;
      if (n > 0) sectionsVisible++;
    });

    status.textContent =
      `Showing ${totalVisible} item${totalVisible === 1 ? "" : "s"} across ${sectionsVisible} domain${sectionsVisible === 1 ? "" : "s"}.`;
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
</script>