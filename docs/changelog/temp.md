<style>
  /* Known Issues tables */
/* .compact-table-no-vertical-lines {
  width: 100%;
  table-layout: fixed;
  border-collapse: collapse;
}

.compact-table-no-vertical-lines .domain-row th {
  text-align: left;
  background: #eef1f4;
  font-weight: 700;
  padding: 0.5rem 0.75rem;
} */

.update-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 1.4rem;
  height: 1.4rem;
  border-radius: 50%;
  font-weight: 700;
  line-height: 1;
  color: #fff;
}
.update-new { background: #2e7d32; }
.update-removed { background: #c62828; }

/* FILTER */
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

# New and Removed Tables in Dataset

<div class="archive-controls">
  <div class="archive-controls-row">
    <input
      id="ki-search"
      class="archive-search"
      type="search"
      placeholder="Search table name or instrument...">
    <select id="ki-domain">
      <option value="">All domains</option>
    </select>
    <select id="ki-target">
      <option value="">All update types</option>
    </select>
    <button id="ki-reset" type="button">Clear filters</button>
  </div>
  <div id="ki-status" class="archive-status"></div>
</div>

<div id="ki-empty" class="archive-empty">No matching tables found.</div>

<table class="compact-table-no-vertical-lines" width="100%">
<thead>
<tr>
<th>Table name</th>
<th>Instrument</th>
<th>Update</th>
</tr>
</thead>
<tbody>
<tr class="domain-row">
<th colspan="3">Behavior &amp; Child-Caregiver Interaction</th>
</tr>
<tr>
<td><code>mh_cg_erica_3_9m_final</code></td>
<td>ERICA derived results</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>mh_cg_erica_fcm_adm_3_9m</code></td>
<td>ERICA language of administration</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>mh_cg_mapstl__easi</code></td>
<td>MAPS-EASI</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>mh_ch_mchat</code></td>
<td>MCHAT</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>mh_cg_erica_3_9m</code></td>
<td>ERICA (integrated into new <code>*_final</code> table)</td>
<td><span class="update-icon update-removed" data-type="Removed" title="Removed" aria-label="Removed">&minus;</span></td>
</tr>
<tr>
<td><code>mh_cg_erica_rel_3_9m</code></td>
<td>ERICA (integrated into new <code>*_final</code> table)</td>
<td><span class="update-icon update-removed" data-type="Removed" title="Removed" aria-label="Removed">&minus;</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Biospecimens &amp; Omics</th>
</tr>
<tr>
<td><code>bio_bm_biosample_blood_results</code></td>
<td>Blood PEth</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Demographics</th>
</tr>
<tr>
<td><code>par_visit_data</code></td>
<td>Visit Info (see new Dynamic Participant Info table)</td>
<td><span class="update-icon update-removed" data-type="Removed" title="Removed" aria-label="Removed">&minus;</span></td>
</tr>
<tr>
<td><code>sed_basic_demographics</code></td>
<td>Basic Demographics (see new Static Participant Info table)</td>
<td><span class="update-icon update-removed" data-type="Removed" title="Removed" aria-label="Removed">&minus;</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">HBCD General</th>
</tr>
<tr>
<td><code>par_gd_dyn</code></td>
<td>Dynamic Participant Information</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>par_gd_stc</code></td>
<td>Static Participant Information</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Neurocognition &amp; Language</th>
</tr>
<tr>
<td><code>ncl_ch_cdiwsen</code></td>
<td>CDI Words &amp; Sentences (English)</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>ncl_ch_cdiwses</code></td>
<td>CDI Words &amp; Sentences (Spanish)</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>ncl_ch_di__v06</code></td>
<td>Deferred Imitation Task</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>ncl_ch_nbtb</code></td>
<td>NIH Baby Toolbox</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Novel Tech &amp; Wearable Sensors</th>
</tr>
<tr>
<td><code>nt_ch_biosensor_desc-kinematics_recording-20_motion</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_ch_biosensor_desc-kinematics_recording-25_motion</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_ch_biosensor_leg-left_desc-accelerationpa_summary</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_ch_biosensor_leg-left_desc-jerkpa_summary</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_ch_biosensor_leg-right_desc-accelerationpa_summary</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_ch_biosensor_leg-right_desc-jerkpa_summary</code></td>
<td>Infant Leg Motion</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_pa_gabi_rcpt</code></td>
<td>GABI Receipt</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>nt_pa_gabi_setup</code></td>
<td>GABI Setup</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Physical Health</th>
</tr>
<tr>
<td><code>ph_cg_cnq</code></td>
<td>Child Nutrition Questionnaire</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>ph_cg_pedsql</code></td>
<td>Pediatric Quality of Life (PEDsQL)</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Pregnancy &amp; Exposures (+SU)</th>
</tr>
<tr>
<td><code>pex_bm_assistv4</code></td>
<td>ASSIST V4</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Social &amp; Environmental Determinants</th>
</tr>
<tr>
<td><code>sed_cg_tic</code></td>
<td>Transitions in Care Questionnaire</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr class="domain-row">
<th colspan="3">Tabular Imaging</th>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_ad</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_ak</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_fa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_kfa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_md</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_mk</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_mkt</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_rd</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_rk</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_ad</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_dti_fa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_gfa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_iso</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_md</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_qa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd1</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd2</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ad</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_fa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_li</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ng</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ngpar</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ngperp</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_pa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_path</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rd</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtap</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtop</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtpp</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_ad</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_fa</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_li</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_rd</code></td>
<td>QSIRecon</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
<tr>
<td><code>mri_gd_info</code></td>
<td>MRI Scanner Information</td>
<td><span class="update-icon update-new" data-type="New" title="New" aria-label="New">+</span></td>
</tr>
</tbody>
</table>


<script>
document.addEventListener("DOMContentLoaded", function () {
  const searchInput = document.getElementById("ki-search");
  const domainSelect = document.getElementById("ki-domain");
  const typeSelect = document.getElementById("ki-target");
  const resetButton = document.getElementById("ki-reset");
  const status = document.getElementById("ki-status");
  const emptyMessage = document.getElementById("ki-empty");
  const table = document.querySelector("table.compact-table-no-vertical-lines");

  if (!searchInput || !table) return;

  // Single table: a "domain-row" subsection header precedes each domain's rows.
  // Data columns: 0 Table name | 1 Instrument | 2 Update Type
  const groups = [];
  table.querySelectorAll("tbody tr").forEach(row => {
    if (row.classList.contains("domain-row")) {
      groups.push({ header: row, domain: row.textContent.trim(), rows: [] });
    } else if (groups.length) {
      groups[groups.length - 1].rows.push(row);
    }
  });

  groups.forEach(g => domainSelect.add(new Option(g.domain, g.domain)));

  const types = new Set();
  groups.forEach(g => g.rows.forEach(row => {
    const value = row.cells[2]?.querySelector("[data-type]")?.dataset.type;
    if (value) types.add(value);
  }));
  Array.from(types)
    .sort((a, b) => a.localeCompare(b, undefined, { sensitivity: "base" }))
    .forEach(value => typeSelect.add(new Option(value, value)));

  function normalize(value) {
    return value.toLowerCase().replace(/\s+/g, " ").trim();
  }

  function applyFilters() {
    const search = normalize(searchInput.value);
    const domain = domainSelect.value;
    const type = typeSelect.value;
    let totalVisible = 0;
    let groupsVisible = 0;

    groups.forEach(g => {
      let visible = 0;
      g.rows.forEach(row => {
        const name = row.cells[0]?.textContent || "";
        const instrument = row.cells[1]?.textContent || "";
        const typeValue = row.cells[2]?.querySelector("[data-type]")?.dataset.type || "";

        const show =
          (!domain || g.domain === domain) &&
          (!search || normalize(name).includes(search) || normalize(instrument).includes(search)) &&
          (!type || typeValue === type);

        row.style.display = show ? "" : "none";
        if (show) visible++;
      });
      g.header.style.display = visible > 0 ? "" : "none";
      if (visible > 0) groupsVisible++;
      totalVisible += visible;
    });

    status.textContent =
      `Showing ${totalVisible} table${totalVisible === 1 ? "" : "s"} across ${groupsVisible} domain${groupsVisible === 1 ? "" : "s"}.`;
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
