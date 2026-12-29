<style>
.wy-nav-content {
    width: 90% !important;
    max-width: 90% !important;
    flex-grow: 1 !important;
}
/* TABLE HELPERS */
caption.visually-hidden {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0, 0, 0, 0);
  white-space: nowrap;
}
/* RELEASE DATE BANNER */
.release-banner {
  background: #f2f6fc;
  padding: 12px 20px;
  border-radius: 10px;
  text-align: center;
  margin-bottom: 25px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}
.release-banner .release-text {
  font-size: 1.1em;
  font-weight: 600;
  color: #2a5d9f;
}
.file-data-badge {
  display: inline-block;
  margin-right: 0.6em;
  padding: 0.1em 0.55em;
  border-radius: 999px;
  background: #f97316;
  color: #fff;
  font-size: 0.85em;
  font-weight: 600;
  white-space: nowrap;
}

.release-banner .release-icon {
  margin-right: 8px;
  vertical-align: 1px;
}

/* STATS GRID */
.stats-grid {
  display: flex;
  flex-wrap: wrap;
  gap: 20px;
  margin: 24px 0;
  align-items: stretch;
}
.card {
  flex: 1 1 260px;
  display: flex;
  flex-direction: column;
  background: #f9fafb;
  border: 1px solid #e5e7eb;
  padding: 22px;
  border-radius: 14px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.05);
  text-align: center;
}
.card h3 {
  margin: 0 0 18px 0;
  font-size: 0.95rem;
  font-weight: 700;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  color: #6b7280;
}
.metric {
  font-size: 2.4rem;
  font-weight: 700;
  line-height: 1;
  color: #1d4f91;
  margin-bottom: auto;
}
.metric-sub {
  font-size: 1.15rem;
  font-weight: 600;
  color: #1d4f91;
  margin: 8px 0;
}
.detail {
  margin-top: 18px;

  font-size: 0.9rem;
  line-height: 1.5;

  color: #4b5563;
}
.muted {
  color: #6b7280;
  font-weight: 500;
}
</style>

# Release Notes & History

## Release 3.0 Overview

<div class="release-banner">
  <span class="release-text">
    <i class="fa-solid fa-calendar release-icon"></i>
    Release Date: 2026-11-XX
  </span>
</div>

<div class="stats-grid">
  <div class="card">
    <h3>Participants</h3>
    <div class="metric">
      5,467
    </div>
  </div>
  <div class="card">
    <h3>Total Visits</h3>
    <div class="metric">
      16,853
    </div>
    <div class="detail">
      <b>V01</b>: 4,672  |   <b>V02</b>: 3,820
      <br>
      <b>V03</b>: 2,792 | <b>V04</b>: 1,909
      <br>
      <b>V05</b>: 1,784  |   <b>V06</b>: 686
      <br>
      <b>V07</b>: 587  |   <b>V07a</b>: 603
    </div>
  </div>
  <div class="card">
    <h3>By Sex</h3>
    <div class="metric-sub">
      848 Unknown <span class="muted">[V01]</span>
    </div>
    <div class="metric-sub">
      2,568 F | 2,051 M <span class="muted">[V02+]</span>
    </div>
  </div>
</div>

## At a Glance

<!-- SUGGESTION: readers currently reach the Release 2 -> 3 breaking change (hash IDs / folder names) only after ~350 lines. Surface it and the headline changes first. -->
<div class="banner data-warning">
<span class="emoji"><i class="fas fa-exclamation-triangle"></i></span>
<span class="text"><b>Upgrading from Release 2?</b> Derivative hash IDs and folder names changed for all MRI data. Update any existing scripts before running them on Release 3 data. See <a href="#pipeline-version-hash-id-changes">Pipeline Version &amp; Hash ID Changes</a>.</span>
</div>
<p></p>

<ul class="at-a-glance">
<li><b>New datasets:</b> new tabulated tables and file-based data. See <a href="#new-datasets">New Datasets</a>.</li>
<li><b>New domain:</b> <i>Demographics</i> is replaced by <i>HBCD General</i>. See <a href="#new-domain-hbcd-general">New Domain: HBCD General</a>.</li>
<li><b>Reprocessed:</b> updated pipeline versions, including Infant fMRIPrep and XCP-D. See <a href="#updated-pipeline-versions">Updated Pipeline Versions</a>.</li>
<li><b>Added processing:</b> T1w-only sessions at V04 and V06, ECG pipeline outputs, ModelArrayIO outputs. See <a href="#additional-t1w-only-processing">T1w-only processing</a>.</li>
<li><b>Resolved issues:</b> see <a href="#30-resolved-known-issues-updates">3.0 Resolved Known Issues &amp; Updates</a>.</li>
<li><b>Inclusion rules:</b> see <a href="#exclusion-criteria-filters">Exclusion Criteria &amp; Filters</a>.</li>
</ul>

## New Datasets
Release 3.0 includes over 10 new study measures as well as new tables provided in more readily available formats for analysis for existing measures (e.g. ERICA, QSIRecon, and MRI Scanner Information).

<table class="compact-table-no-vertical-lines" width="100%">
<thead>
<tr>
<th>Domain</th>
<th>Instrument/Study Data</th>
<th>Table name(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td rowspan="3">
<i class="fa fa-people-arrows table-icon-left"></i>
<a href="../../instruments/#behavior-caregiver-child-interaction">Behavior &amp; CH-CG Interaction</a></td>
<td>ERICA<sup><a href="#fn1" id="fnref1">1</a></sup></td>
<td><code>mh_cg_erica_3_9m_final</code>; <code>mh_cg_erica_fcm_adm_3_9m</code></td>
</tr>
<tr>
<td>MAPS-EASI (Toddler)</td>
<td><code>mh_cg_mapstl__easi</code></td>
</tr>
<tr>
<td>MCHAT</td>
<td><code>mh_ch_mchat</code></td>
</tr>
<tr>
<td>
<i class="fa fa-vial table-icon-left"></i>
<a href="../../instruments/#biospecimen-omics">Biospecimens &amp; Omics</a></td>
<td>Blood PEth</td>
<td><code>bio_bm_biosample_blood_results</code></td>
</tr>
<tr>
<td>
<i class="fa-solid fa-file-waveform table-icon-left"></i>
<a href="../../instruments/#eeg">EEG</a></td>
<td>Processed ECG dataset</td>
<td><i>File-based HBCD-ECG pipeline derivatives</i></td>
</tr>
<tr>
<td rowspan="2">
<i class="fas fa-id-card table-icon-left"></i>
<a href="../../instruments/#hbcd-general">HBCD General</a><sup><a href="#fn2" id="fnref2">2</a></sup></td>
<td>Dynamic Participant Information</td>
<td><code>par_gd_dyn</code></td>
</tr>
<tr>
<td>Static Participant Information</td>
<td><code>par_gd_stc</code></td>
</tr>
<tr>
<td rowspan="3">
<i class="fa-solid fa-puzzle-piece table-icon-left"></i>
<a href="../../instruments/#neurocognition-language">Neurocognition &amp; Language</a></td>
<td>MacArthur-Bates CDI-2 Language</td>
<td><code>ncl_ch_cdiwsen</code>; <code>ncl_ch_cdiwses</code></td>
</tr>
<tr>
<td>Deferred Imitation Task</td>
<td><code>ncl_ch_di__v06</code></td>
</tr>
<tr>
<td>NIH Baby Toolbox</td>
<td><code>ncl_ch_nbtb</code></td>
</tr>
<tr>
<td rowspan="3">
<i class="fa fa-microchip table-icon-left"></i>
<a href="../../instruments/#novel-technologies-wearable-sensors">Novel Tech &amp; Wearables</a></td>
<td>Infant Leg Motion</td>
<td><details class="name-list">
<summary>Show table names</summary>
<code>nt_ch_biosensor_desc-kinematics_recording-20_motion</code><br>
    <code>nt_ch_biosensor_desc-kinematics_recording-25_motion</code><br>
    <code>nt_ch_biosensor_leg-left_desc-accelerationpa_summary</code><br>
    <code>nt_ch_biosensor_leg-left_desc-jerkpa_summary</code><br>
    <code>nt_ch_biosensor_leg-right_desc-accelerationpa_summary</code><br>
    <code>nt_ch_biosensor_leg-right_desc-jerkpa_summary</code>
</details></td>
</tr>
<tr>
<td rowspan="2">Infant Heart Rate</td>
<td><code>nt_pa_gabi_rcpt</code>; <code>nt_pa_gabi_setup</code></td>
</tr>
<tr>
<td><i>File-based raw BIDS data</i></td>
</tr>
<tr>
<td rowspan="2">
<i class="fa fa-heart-pulse table-icon-left"></i>
<a href="../../instruments/#physical-health">Physical Health</a></td>
<td>Child Nutrition Questionnaire</td>
<td><code>ph_cg_cnq</code></td>
</tr>
<tr>
<td>Pediatric Quality of Life (PEDsQL)</td>
<td><code>ph_cg_pedsql</code></td>
</tr>
<tr>
<td>
<i class="fa-solid fa-baby table-icon-left"></i>
<a href="../../instruments/#pregnancy-exposure-including-substance-use">Pregnancy &amp; Exposures (+SU)</a></td>
<td>ASSIST V4</td>
<td><code>pex_bm_assistv4</code></td>
</tr>
<tr>
<td>
<i class="fas fa-city table-icon-left"></i>
<a href="../../instruments/#social-environmental-determinants">Social &amp; Env Determinants</a></td>
<td>Transitions in Care Questionnaire</td>
<td><code>sed_cg_tic</code></td>
</tr>
<tr>
<td rowspan="5">
<i class="fa fa-brain table-icon-left"></i>
<a href="../../instruments/#imaging">Imaging</a></td>
<td>Diffusion MRI- QSIRecon tables</td>
<td><details class="name-list">
<summary>Show table names</summary>
<code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_ad</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_ak</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_fa</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_kfa</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_md</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_mk</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_mkt</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_rd</code><br>
    <code>img_qsirecon-dipydki_space-acpc_bundles-dsistudio_scalarstats_dki_rk</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_ad</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_dti_fa</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_gfa</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_iso</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_md</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_qa</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd1</code><br>
    <code>img_qsirecon-dsistudio_space-acpc_bundles-dsistudio_scalarstats_rd2</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ad</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_fa</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_li</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ng</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ngpar</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_ngperp</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_pa</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_path</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rd</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtap</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtop</code><br>
    <code>img_qsirecon-tortoise-model-mapmri_space-acpc_bundles-dsistudio_scalarstats_rtpp</code><br>
    <code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_ad</code><br>
    <code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_fa</code><br>
    <code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_li</code><br>
    <code>img_qsirecon-tortoise-model-tensor_space-acpc_bundles-dsistudio_scalarstats_rd</code>
</details></td>
</tr>
<tr>
<td>Source DICOMs</td>
<td><i>File-based source data for all modalities</i></td>
</tr>
<tr>
<td>XCP-D ModelArrayIO</td>
<td><i>File-based pipeline derivatives</i></td>
</tr>
<tr>
<td>MRI Scanner Information<sup><a href="#fn3" id="fnref3">3</a></sup></td>
<td><code>mri_gd_info</code></td>
</tr>
</tbody>
</table>

<div class="footnotes">
<ol>
<li id="fn1">The two separate ERICA tables for codes (<code>mh_cg_erica_3_9m</code>) and reliabilty (<code>mh_cg_erica_rel_3_9m</code>) in Release 2 were integrated and replaced with a single derived table for 3.0 (<code>mh_cg_erica_3_9m_final</code>). ERICA also includes a new table with information on language of administration (<code>mh_cg_erica_fcm_adm_3_9m</code>).<a href="#fnref1" aria-label="Back to table">&#8617;</a></li>
<li id="fn2">The Demographics domain was renamed to HBCD General and its tables were supplanted by two newly organized tables for Dynamic and Static Participant Information. See <a href="#new-domain-hbcd-general">section below</a> for details. <a href="#fnref2" aria-label="Back to table">&#8617;</a></li>
<li id="fn3">MRI scanner information in prior releases was only available within individual SCANS tsv files located in participant- and session-specific raw BIDS folders. This information is now additionally provided as single tsv file consolidated across the raw BIDS dataset.<a href="#fnref3" aria-label="Back to table">&#8617;</a></li>
</ol>
</div>

## New Domain: HBCD General
Through Release 2.1, the **Demographics** domain included two tables containing derived participant information, *Visit Information* (`par_visit_data`) and *Basic Demographics* (`sed_basic_demographics`). For Release 3.0, the Demographics domain and associated tables were removed and replaced with **HBCD General**, with information reorganized into the following tables:

- **Dynamic Participant Information** (`par_gd_dyn`): information that may change over time and is therefore represented longitudinally
- **Static Participant Information** (`par_gd_stc`): information that remains constant across visits, such as sex assigned at birth and race/ethnicity

## Pipeline & Derivative Updates
The following table lists data that were either reprocessed with updated pipeline versions or processed through newly included pipelines for Release 3.0. Full processing specifications for each pipeline can be found in the external HBCD Processing Documentation under 'Tools' (see sites for [Release 2.0](https://hbcd-cbrain-processing.readthedocs.io/release_2.0/tool_details.html#tool-names) and [Release 3.0](https://hbcd-cbrain-processing.readthedocs.io/release_3.0/tool_details.html#tool-in-cbrain)).

<!-- dd 1-2 sentences on key changes in these versions (bug fixes/behavior changes) with links to the Infant fMRIPrep and XCP-D release notes, and state whether Release 2 and Release 3 derivatives can be combined in one analysis. -->

<table class="table-no-vertical-lines" width="100%">
<caption class="visually-hidden">Pipeline versions and hash IDs, Release 2 to Release 3</caption>
<thead>
<tr>
  <th>Modality</th>
  <th>Pipeline</th>
  <th>Version (Release 2 &rarr; Release 3)</th>
</tr>
</thead>
<tbody>
<!-- Imaging -->
<tr>
  <td><strong>Structural & Functional Imaging</strong></td>
  <td><strong>Infant fMRIPrep</strong></td>
  <td><code>25.2.0</code> &rarr; <code>26.0.1</code></td>
</tr>
<tr>
  <td rowspan="2"><strong>Functional MRI</strong></td>
    <td><strong>XCP-D</strong></td>
  <td><code>0.12.0</code> &rarr; <code>26.2.0</code></td>
</tr>
<tr>
  <td><strong>XCP-D ModelArrayIO</strong></td>
  <td><i>New for 3.0</i>: <a href="https://hbcd-cbrain-processing.readthedocs.io/release_3.0/modelarrayio.html#xcp-d-hash-modelarrayio"><code>26.0.0</code></a></td>
</tr>
<!-- EEG -->
<tr>
  <td><strong>ECG</strong></td>
  <td><strong>HBCD-ECG</strong></td>
  <td><i>New for 3.0</i>: <a href="https://hbcd-cbrain-processing.readthedocs.io/release_3.0/tools/hbcd_ecg.html"><code>1.0.0</code></a></td>
</tr>
<tr>
  <td><strong>EEG</strong></td>
  <td><strong>HBCD-MADE</strong></td>
  <td><a href="https://hbcd-cbrain-processing.readthedocs.io/release_2.0/tools/made.html"><code>1.6.1</code></a> &rarr; <a href="https://hbcd-cbrain-processing.readthedocs.io/release_3.0/tools/made.html"><code>1.7.0</code></a></td>
</tr>
</tbody>
</table>

### Additional T1w-only processing
In addition to the inclusion of more participant data, Release 3.0 also includes processed data for V04 and V06 sessions where only a T1w was acquired. At these ages, a T1w alone is sufficient to produce high-quality processed outputs, so a T2w is not required.

<!-- TODO: add which pipelines/surface workflows process T1w-only sessions, how many sessions are affected (link to the derivative counts below), whether outputs differ from T1w+T2w sessions, and a citation supporting the T1w-sufficiency statement. -->

### Derivative Availability by Visit

The table below summarizes the number of participants with available derivatives for each processing pipeline, by study visit. Note that derivatives folders containing different hash IDs represent distinct processing workflows. The &mdash; is displayed in cases where the processing workflow is not applicable: for example, Infant fMRIPrep run with M-CRIB-S for surface reconstruction (indicated by `hash-d902942d`) is only used for V02 data. In addition, participants may be represented across multiple visits and pipelines, so a sum of counts across versions represents the total number of unique participant sessions across the study, not unique participants.

<table class="compact-table-no-vertical-lines derivatives-table">
<thead>
<tr>
  <th rowspan="2" scope="col">Modality</th>
  <th rowspan="2" scope="col">Pipeline</th>
  <th rowspan="2" scope="col">Derivatives Folder</th>
  <th colspan="4" scope="colgroup" class="visit-group">Participant Count by Visit</th>
</tr>
<tr>
  <th scope="col">V02</th>
  <th scope="col">V03</th>
  <th scope="col">V04</th>
  <th scope="col">V06</th>
</tr>
</thead>
<tbody>
<!-- Biosensors -->
<tr>
  <td class="modality">Biosensors</td>
  <td>HBCD-Motion</td>
  <td><code>hbcd_motion</code></td>
  <td>2108</td>
  <td>1462</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
<!-- ECG/EEG -->
<tbody>
<tr>
  <td class="modality">ECG</td>
  <td>HBCD-ECG</td>
  <td><code>hbcd_ecg</code></td>
  <td class="na">&mdash;</td>
  <td>2,795</td>
  <td>1,846</td>
  <td>713</td>
</tr>
<tr>
  <td class="modality">EEG</td>
  <td>HBCD-MADE</td>
  <td><code>made</code></td>
  <td class="na">&mdash;</td>
<td>2,767</td>
<td>1,816</td>
<td>694</td>
</tr>
<!-- Structural MRI -->
<tr>
  <td rowspan="5" class="modality">Structural MRI</td>
  <td>BIBSNet</td>
  <td><code>bibsnet</code></td>
  <td>3,374</td>
  <td>1,855</td>
  <td>1,119</td>
  <td>362</td>
</tr>
<tr>
  <td>BME-X</td>
  <td><code>bme_x</code></td>
  <td>3,300</td>
  <td>1,685</td>
  <td>1,003</td>
  <td>306</td>
</tr>
<tr>
  <td rowspan="2">FreeSurfer</td>
  <td><code>freesurfer-364caa63</code></td>
  <td>1,313</td>
  <td>1,258</td>
  <td>1,060</td>
  <td>310</td>
</tr>
<tr>
  <td><code>freesurfer-d902942d</code></td>
  <td>2,926</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
<tr>
  <td>M-CRIB-S</td>
  <td><code>mcribs-d902942d</code></td>
  <td>2,922</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
</tbody>
<!-- Quantitative MRI -->
<tbody>
<tr>
  <td rowspan="2" class="modality">Quantitative MRI</td>
  <td>qMRI-PostProc</td>
  <td><code>qmri_postproc</code></td>
  <td>1,433</td>
  <td>830</td>
  <td>418</td>
  <td>110</td>
</tr>
<tr>
  <td>SyMRI</td>
  <td><code>symri</code></td>
  <td>1,591</td>
  <td>874</td>
  <td>513</td>
  <td>173</td>
</tr>
</tbody>
<!-- Structural & Functional MRI -->
<tbody>
<tr>
  <td rowspan="3" class="modality">Structural &amp; Functional MRI</td>
  <td>MRIQC</td>
  <td><code>mriqc</code></td>
  <td>3,542</td>
  <td>1,882</td>
  <td>1,123</td>
  <td>365</td>
</tr>
<tr>
  <td rowspan="2">Infant fMRIPrep</td>
  <td><code>nibabies-364caa63</code></td>
  <td>1,315</td>
  <td>1,261</td>
  <td>1,060</td>
  <td>309</td>
</tr>
<tr>
  <td><code>nibabies-d902942d</code></td>
  <td>2,941</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
</tbody>
<!-- Functional MRI -->
<tbody>
<tr>
  <td rowspan="4" class="modality">Functional MRI</td>
  <td rowspan="2">XCP-D</td>
  <td><code>xcp_d-364caa63+7a4c379b</code></td>
  <td>987</td>
  <td>923</td>
  <td>676</td>
  <td>188</td>
</tr>
<tr>
  <td><code>xcp_d-d902942d+7a4c379b</code></td>
  <td>2,212</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
<tr>
  <td rowspan="2">XCP-D ModelArrayIO</td>
  <td><code>xcp_d-364caa63+7a4c379b-ModelArrayIO</code></td>
  <td>987</td>
  <td>923</td>
  <td>676</td>
  <td>188</td>
</tr>
<tr>
  <td><code>xcp_d-d902942d+7a4c379b-ModelArrayIO</code></td>
  <td>2,212</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
  <td class="na">&mdash;</td>
</tr>
</tbody>
<!-- Diffusion MRI -->
<tbody>
<tr>
  <td rowspan="3" class="modality">Diffusion MRI</td>
  <td>QSIPrep</td>
  <td><code>qsiprep</code></td>
  <td>2,646</td>
  <td>1,387</td>
  <td>686</td>
  <td>160</td>
</tr>
<tr>
  <td>QSIRecon</td>
  <td class="folder-list">
    <code>qsirecon</code>
    <code>qsirecon-DIPYDKI</code>
    <code>qsirecon-DSIStudio</code>
    <code>qsirecon-TORTOISE_model-MAPMRI</code>
    <code>qsirecon-TORTOISE_model-tensor</code>
  </td>
  <td>2,634</td>
  <td>1,374</td>
  <td>684</td>
  <td>156</td>
</tr>
<tr>
  <td>QSIRecon ModelArrayIO</td>
  <td><code>qsirecon-ModelArrayIO</code></td>
  <td>2,634</td>
  <td>1,374</td>
  <td>684</td>
  <td>156</td>
</tr>
</tbody>
<!-- Magnetic Resonance Spectroscopy -->
<tbody>
<tr>
  <td class="modality">MRS</td>
  <td>Osprey</td>
  <td><code>osprey</code></td>
  <td>1,527</td>
  <td>736</td>
  <td>381</td>
  <td>102</td>
</tr>
</tbody>
</table>

## Critical Name Changes
<div class="banner data-warning">
<span class="emoji"><i class="fas fa-exclamation-triangle"></i></span>
<span class="text">Users with existing scripts that reference derivative folder names, file names, or hash IDs from Release 2 should update these references when working with Release 3 data.</span>
</div>
<p></p>

In addition to the new and removed/replaced tables described in [New Datasets](#new-datasets), two major naming updates were made for 3.0:

##### Case Changes
All table names were updated to include only lower case letters. This impacted 45 EEG and Imaging table names: see 2.1 and corresponding 3.0 table names in [3.0-Updated_Table_Names-Change_in_Cas.csv](../resources/3.0-Updated_Table_Names-Change_in_Case.csv).

##### EEG
The `acq-eeg` label was added to HBCD-MADE `ERPSummaryStats` derivatives, so in addition to the changes to lower case, the file names from Release 2 → Release 3 are:

- `eeg_made_task-FACE_ERPSummaryStats` → `eeg_made_task-face_acq-eeg_erpsummarystats`     
- `eeg_made_task-MMN_ERPSummaryStats` → `eeg_made_task-mmn_acq-eeg_erpsummarystats`     
- `eeg_made_task-RS_ERPSummaryStats` → `eeg_made_task-rs_acq-eeg_erpsummarystats`   

##### MRI Hash IDs
All structural and functional MRI data were reprocessed with updated versions of Infant fMRIPrep and XCP-D and therefore have new hash IDs. Hash IDs correspond to unique processing configurations and are included in all derivative folder names, file names, and corresponding tabulated derivatives (where available).

<table class="table-no-vertical-lines" width="100%">
<caption class="visually-hidden">Pipeline versions and hash IDs, Release 2 to Release 3</caption>
<thead>
<tr>
  <th>Pipeline</th>
  <th>Surface Reconstruction Workflow</th>
  <th>Version (Release 2 &rarr; Release 3)</th>
  <th>Hash ID (Release 2 &rarr; Release 3)</th>
</tr>
</thead>
<tbody>
<!-- Infant fMRIPrep -->
<tr>
  <td rowspan="2"><strong>Infant fMRIPrep</strong></td>
  <td>M-CRIB-S</td>
  <td rowspan="2"><code>25.2.0</code> &rarr; <code>26.0.1</code></td>
  <td><code>0f306a2f</code> &rarr; <code>d902942d</code></td>
</tr>
<tr>
  <td>Infant FreeSurfer</td>
  <td><code>2afa9081</code> &rarr; <code>364caa63</code></td>
</tr>

<!-- XCP-D -->
<tr>
  <td><strong>XCP-D</strong></td>
  <td>N/A</td>
  <td><code>0.12.0</code> &rarr; <code>26.2.0</code></td>
  <td><code>0ef9c88a</code> &rarr; <code>7a4c379b</code></td>
</tr>

</tbody>
</table>

**NOTE:** Infant FreeSurfer and M-CRIB-S are executed within the Infant fMRIPrep pipeline for surface reconstruction and thus inherit its hash ID. However, note that there were no updates to the versions of these utilities themselves between pipeline versions.


<div id="hashid-details" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Comprehensive list of derivative folders with updated hash IDs</span>
    <a class="anchor-link" href="#hashid-details" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content">
<p>The table below summarizes the corresponding changes to derivative folder names between releases. Note that XCP-D derivative folder names include both the Infant fMRIPrep and XCP-D hash IDs, separated by a <code>+</code>, following the pattern <code>xcp_d-{Infant fMRIPrep hash}+{XCP-D hash}</code>. Note that Infant fMRIPrep is distributed as NiBabies and therefore appears as <code>nibabies-*</code> in derivative folder names.</p>
<table class="table-no-vertical-lines" width="100%">
<caption class="visually-hidden">Derivative folder names, Release 2 and Release 3</caption>
<thead>
<tr>
  <th>Pipeline</th>
  <th>Surface Reconstruction Workflow</th>
  <th>Release 2</th>
  <th>Release 3</th>
</tr>
</thead>
<tbody>

<!-- Infant fMRIPrep -->
<tr>
  <td rowspan="2"><strong>Infant fMRIPrep</strong></td>
  <td>M-CRIB-S</td>
  <td><code>nibabies-0f306a2f</code></td>
  <td><code>nibabies-d902942d</code></td>
</tr>
<tr>
  <td>Infant FreeSurfer</td>
  <td><code>nibabies-2afa9081</code></td>
  <td><code>nibabies-364caa63</code></td>
</tr>

<!-- FreeSurfer -->
<tr>
  <td rowspan="2"><strong>FreeSurfer</strong></td>
  <td>M-CRIB-S</td>
  <td><code>freesurfer-0f306a2f</code></td>
  <td><code>freesurfer-d902942d</code></td>
</tr>
<tr>
  <td>Infant FreeSurfer</td>
  <td><code>freesurfer-2afa9081</code></td>
  <td><code>freesurfer-364caa63</code></td>
</tr>

<!-- M-CRIB-S -->
<tr>
  <td><strong>M-CRIB-S</strong></td>
  <td>M-CRIB-S</td>
  <td><code>mcribs-0f306a2f</code></td>
  <td><code>mcribs-d902942d</code></td>
</tr>

<!-- XCP-D -->
<tr>
  <td rowspan="2"><strong>XCP-D</strong></td>
  <td>M-CRIB-S</td>
  <td><code>xcp_d-0f306a2f+0ef9c88a</code></td>
  <td><code>xcp_d-d902942d+7a4c379b</code></td>
</tr>
<tr>
  <td>Infant FreeSurfer</td>
  <td><code>xcp_d-2afa9081+0ef9c88a</code></td>
  <td><code>xcp_d-364caa63+7a4c379b</code></td>
</tr>

</tbody>
</table>
</div>


## 3.0 Resolved Known Issues & Updates

<p style="font-size: 1.1em; color: #555; text-align: center;">
<i class="fas fa-bug" style="color: #f97316; font-size: 1em;"></i> = Resolved Known Issue &nbsp;&nbsp;&nbsp;
<i class="fa-solid fa-rotate" style="color: #199bd6; font-size: 1em;"></i> = Data Enhancement</p>

<!-- BEGIN RELEASE_ISSUES_TABLE -->
##### All Data

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Implausible GA</td>
<td>Implausible <code>gestational_age</code> values resolved; GA values are now positive and &lt;45 weeks.</td>
</tr>
<tr>
<td>Incorrect JSONs</td>
<td>Corrected JSON metadata (e.g. <code>type_data</code>) for several instruments (APA 1/2, Bayley-4, EEG Form-2, etc.) to correspond with central data dictionary updates made for release 2.1.</td>
</tr>
</tbody></table>


##### Behavior &amp; Child-Caregiver Interaction

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>CHAOS</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>ERICA</td>
<td>Addition of age and <code>date_taken</code> fields.</td>
</tr>
<tr>
<td>ERICA</td>
<td>Reliability codes are now included in the primary coding dataset; users no longer need to merge and clean data manually.</td>
</tr>
<tr>
<td>FAD</td>
<td>Corrected scores from <code>0</code> to null when fewer than 3 item responses (n=4, V06).</td>
</tr>
<tr>
<td>FAD</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>IBQ-R &amp; ECBQ</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>MAPS-EASI</td>
<td>Addition of the MAPS-EASI- Toddler.</td>
</tr>
<tr>
<td>MAPS-TL</td>
<td>Remove field <code>mh_cg_mapdb__inf_total_score_note</code>.</td>
</tr>
<tr>
<td>MAPS-TL</td>
<td>Text entered in score fields when scores are missing moved to the corresponding <code></code>notes` fields.</td>
</tr>
<tr>
<td>MAPS-TL (&lt;1yr)</td>
<td>Set score of <code>0</code> to null for participants with no item responses (n=4).</td>
</tr>
<tr>
<td>MAPS-TL (Tod)</td>
<td>Pro-rated scoring for <code>mh_cg_mapdb__tod</code> implemented.</td>
</tr>
<tr>
<td>MAPS-TL, ecPROMIS</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>MCHAT</td>
<td>Addition of the Modified Checklist for Autism in Toddlers (MCHAT).</td>
</tr>
<tr>
<td>ecPROMIS CC</td>
<td>Corrected <code>mh_cg_pms__cc__inf</code> scoring from '0' to 'null' for 12 V03 participants with &lt;3 item responses.</td>
</tr>
</tbody></table>


##### Biospecimens &amp; Omics

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Nails</td>
<td>Corrected nail type values in main results table *_nails_results (formerly all values of <code>4</code> / Unknown).</td>
</tr>
<tr>
<td>Nails</td>
<td>When <code>c_ethanol_n</code> is 3 (Quantity Not Sufficient [QNS]), the corresponding <code>c_etoh_n</code> value is recoded to -999 to indicate that testing was not performed and no result is available.</td>
</tr>
</tbody></table>


##### EEG

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>HBCD ECG</td>
<td>Inaugural inclusion of ECG data processed through <a href="https://github.com/DCAN-Labs/HBCD_ECG_pipeline">HBCD ECG pipeline</a>.</td>
</tr>
<tr>
<td>MADE v1.7.0</td>
<td>HBCD-MADE derivatives processed through updated version v1.7.0.</td>
</tr>
</tbody></table>


##### HBCD General

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>FamilyPregnacyID</td>
<td>Addition of 'FamilyPregnacyID' (<code>par_gd_stc_family_preg_id</code>) to identify pregnancies associated with the biological mother.</td>
</tr>
<tr>
<td>MAV01</td>
<td>Corrected Maternal Age at V01 values of 0 for N=14 participants.</td>
</tr>
<tr>
<td>Static Participant Info</td>
<td>Corrected values for the <code>screen_race_multi__*</code> variables (formerly were almost entirely coded as '0').</td>
</tr>
</tbody></table>


##### Imaging

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Anat-only</td>
<td>Addition of processed derivatives for all MRI sessions with high quality structural data present, but missing functional data.</td>
</tr>
<tr>
<td>Derivatives</td>
<td>Validation was updated to exclude participant-session derivative folders that contained only log files and were missing expected pipeline outputs.</td>
</tr>
<tr>
<td>ModelArrayIO</td>
<td>Addition of <a href="https://modelarrayio.readthedocs.io/en/latest/">ModelArray</a> outputs derived from XCP-D and QSIRecon.</td>
</tr>
<tr>
<td>QSIRecon</td>
<td>Addition of tabulated QSIRecon derivatives.</td>
</tr>
<tr>
<td>Scanner info</td>
<td>Scanner information from raw BIDS SCANS TSV files is now consolidated across participants/sessions into <code>mri_gd_info</code>.</td>
</tr>
<tr>
<td>Source DICOMs</td>
<td>Addition of source DICOMs for all imaging modalities.</td>
</tr>
<tr>
<td>V04/V06</td>
<td>Addition of processed V04 and V06 data with only T1w present (this is sufficient for this age range; T2w is not required).</td>
</tr>
<tr>
<td>XCP-D</td>
<td>New XCP-D pipeline outputs processed with version 26.2.0 (as indicated by updated hash IDs).</td>
</tr>
<tr>
<td>fmap QC</td>
<td>Frames containing line artifacts are removed from functional raw BIDS fmap files (in cases where the fmap file passes QC and is therefore used for data processing). Removed frames are documented in the relevant field map sidecar JSONs for which frame removal occurred. Three additional raw data QC fields used to identify frames to remove are now documented in the scans TSV metadata files (see fields containing <code>line2_*</code>). Finally, impacted sessions have been reprocessed post-frame removal.</td>
</tr>
</tbody></table>


##### Neurocognition &amp; Language

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>CDI</td>
<td>Corrected percentile calculations for N=36 cases in which 'Adjusted Percentile' had been incorrectly parsed from 'Total Produced' rather than 'Total Produced Percentile-sex (adjusted).'</td>
</tr>
<tr>
<td>CDI</td>
<td>Include <code>total_produced_percentile_both</code> and <code>total_produced_percentile_both_adjusted</code>.</td>
</tr>
<tr>
<td>CDI-2</td>
<td>Addition of the MacArthur-Bates CDI-2 Language.</td>
</tr>
<tr>
<td>Deferred Imitation</td>
<td>Addition Deferred Imitation Task: Gong and Berry-Go-Round instrument.</td>
</tr>
<tr>
<td>SPM-2</td>
<td>Text entered in score fields when scores are missing moved to the corresponding <code></code>notes` fields.</td>
</tr>
<tr>
<td>SPM-2 Infant</td>
<td>Resolve bug where T-score and 'Interpretive range' are not produced for TSS raw scores of 99 or 100 (for cases where all item-level data is present and values are in range).</td>
</tr>
<tr>
<td>SPM-2 Toddler</td>
<td>Replaced values of 0 with null for items with non-responses and blank corresponding raw and t-score field values (including 'Notes' field).</td>
</tr>
</tbody></table>


##### Novel Tech &amp; Wearable Sensors

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Axivity</td>
<td>Addition of concatenated Axivity table.</td>
</tr>
<tr>
<td>GABI</td>
<td>Addition of raw BIDS data for GABI (infant heart rate).</td>
</tr>
<tr>
<td>GABI</td>
<td><code>Source</code> changed from <code>Parent (Biological Father or Mother)</code> to <code>Child</code>.</td>
</tr>
</tbody></table>


##### Physical Health

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Anthropometrics</td>
<td>Addition of <code>average_bmi</code> and <code>bmi_for_length_{girls|boys}_z_score</code> fields.</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td>Filter ranges will be updated to be visit-specific as current ranges allow biologically implausible values (see <a href="https://docs.hbcdstudy.org/latest/instruments/physhealth/growth/#warning">Range Checks</a>).</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td>Conversion of implausible z scores outside of range +/-4 to null.</td>
</tr>
<tr>
<td>Child Nutrition</td>
<td>Addition of the Child Nutrition Questionnaire.</td>
</tr>
<tr>
<td>PEDsQL</td>
<td>Addition of the PEDsQL instrument.</td>
</tr>
<tr>
<td>ecPROMIS-PAGS</td>
<td>Text entered in score fields when scores are missing moved to the corresponding notes fields.</td>
</tr>
</tbody></table>


##### Pregnancy &amp; Environmental Exposure

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>EPDS</td>
<td>Resolved inconsistent scoring either where (1) item responses present, but score null or (2) all items null, but score is <code>0</code>.</td>
</tr>
<tr>
<td>TLFB</td>
<td>Change TLFB 'source' from Child to Biological Mother.</td>
</tr>
</tbody></table>


##### Social &amp; Environmental Determinants

<table class="compact-table-no-vertical-lines">
<colgroup><col style="width: 20%;"><col style="width: 80%;"></colgroup>
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Demographics</td>
<td>Addition of household roster fields capturing the sex of listed individuals (adult &amp; child tables).</td>
</tr>
<tr>
<td>Demographics</td>
<td>Relationship status questions were incorrectly administered at V02/V03 to all cohorts, but should have been restricted to Alternative Caregivers (ACG) when a change in caregiver occurred. Responses collected in error for non-ACG cohorts are now excluded.</td>
</tr>
<tr>
<td>Demographics</td>
<td>Addition of V6 Adult and V6 Child Demographics.</td>
</tr>
<tr>
<td>Demographics</td>
<td>Corrected roster to restrict to V02 PNR and alternate caregiver cohorts (excluding inappropriate collection at V02/V03).</td>
</tr>
<tr>
<td>HOME-21</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>PROMIS</td>
<td>Score field names updated to distinguish between PSS4 (0–4) and PES (1–5) scales. PSS4: <code>total_score</code> → <code>pss4_total_score</code>; PES raw score: <code>total_raw_score</code> → <code>pes_total_raw_score</code>; PES T-score: <code>scale_score</code> → <code>pes_scale_t_score</code>.</td>
</tr>
<tr>
<td>TIC Questionnaire</td>
<td>Addition of TIC Questionnaire instrument.</td>
</tr>
<tr>
<td>eHITS</td>
<td>Score set to null for participants missing all item responses.</td>
</tr>
<tr>
<td>eHITS</td>
<td>Assign sum score of null instead of 25 in cases where all items have score of 5.</td>
</tr>
</tbody></table><!-- END RELEASE_ISSUES_TABLE -->


## Exclusion Criteria & Filters
The following criteria determine which participants, visits, instrument records, variables, and values are included in the release.

### Participants
- Only CH profiles are included. Profiles with PSCID prefixes `PI`, `QI`, `XI`, or `YI` are excluded.
- Only participants with an `Active` status are included. A list of participants who withdrew consent to share data is available in the [HBCD Private Release Notes](https://hbcd-docs-private.lassoinformatics.com/#download).
- Multiple Birth and Postnatal Recruitment profiles are included selectively, based on profile cleanup procedures.
- Participants with a `Brain Rating` of `Abnormal` are excluded.
- No sites are excluded as of Release 2.0.
<!-- SUGGESTION: confirm this still holds for 3.0 and say so, e.g. "No sites are excluded in Releases 2.0 through 3.0." -->

### Visits
Visit completion is indicated internally by a status of `LaunchPad Complete`, recording that the visit has closed. Only visits marked as `LaunchPad Complete` by the applicable release cutoff date are included. Cutoff dates per release are as follows:

<table class="table-no-vertical-lines">
<thead>
<tr><th>Release</th><th>LaunchPad Complete Cutoff Date</th></tr>
</thead>
<tbody>
<tr>
<td>Releases 1.0 & 1.1</td>
<td>2024-07-01 (exceptions granted to allow manual participant inclusion or exclusion for Release 1.0 only)</td>
</tr>
<tr>
<td>Releases 2.0 & 2.1</td>
<td>2025-07-01</td>
</tr>
<tr>
<td>Release 3.0</td>
<td>2026-07-01</td>
</tr>
</tbody>
</table>

### Instruments
The following instruments are excluded:

- Individual instrument records are excluded when the `Examiner` field for a REDCap survey is not set to `REDCap` (indicates that data were either modified between REDCap and LORIS or entered directly into LORIS).
- Participant & RA Feedback: `adm_cg_fb`, `adm_ra_fb`
- Urgent Events & Participant Alerts: `adm_fd_urgent`, `admin_alert`

### Variables & Values
The following variables and values are excluded:

- Informant (`informant`), Validity (`validity`), Duration (`duration`), and Window Difference (`window_difference`) fields.
- Open-text, descriptive, and line variables.
- Impossible values and extreme or outlier values identified based on defined ranges of acceptable values.
- Select item- and score-level fields, as specified for each instrument.

---

## Release History

Prior release notes are available via prior versions of this site as follows (also accessible via [flyout menu](../help/citation.md#view-archived-release-documentation)).

<table class="table-no-vertical-lines">
<thead>
<tr>
<th>Version</th>
<th>Release Date</th>
<th>Release Notes</th>
</tr>
</thead>
<tbody>

<tr>
<td><strong>2.1</strong></td>
<td>2026-08-14</td>
<td>
  <a href="https://docs.hbcdstudy.org/r2.1/changelog/release-notes/#release-21">
    View Release Notes
  </a>
</td>
</tr>

<tr>
<td><strong>2.0</strong></td>
<td>2026-02-11</td>
<td>
  <a href="https://docs.hbcdstudy.org/r2.0/changelog/release-notes/#release-20">
    View Release Notes
  </a>
</td>
</tr>

<tr>
<td><strong>1.1</strong></td>
<td>2025-10-10</td>
<td>
  <a href="https://docs.hbcdstudy.org/r1.1/changelog/releasenotes/#version-r11">
    View Release Notes
  </a>
</td>
</tr>

<tr>
<td><strong>1.0</strong></td>
<td>2025-06-26</td>
<td>
  <a href="https://docs.hbcdstudy.org/r1.0/changelog/versions/R1/">
    View Release Notes
  </a>
</td>
</tr>
</tbody>
</table>

