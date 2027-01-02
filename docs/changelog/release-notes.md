<div class="admin-note" markdown="1">
LUCI NOTES:

- Update at a glance section after changes made
- Missing mention of specific visits included. had specific notes for V06 in particular: Addition of V06 for Med History V1 and Adult & Child Demographics
</div>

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

<div class="banner data-warning">
<span class="emoji"><i class="fas fa-exclamation-triangle"></i></span>
<span class="text"><b>Upgrading from Release 2?</b>  All table names are now lower case and MRI derivative hash IDs have changed. Update any existing scripts before running them on Release 3 data. See <a href="#critical-name-changes">Critical Name Changes</a>.</span>
</div>

<ul class="at-a-glance">
<li><b>New datasets:</b> new study instruments datasets for existing measures. See <a href="#new-datasets">New Datasets</a>.</li>
<li><b>New domain:</b> <i>Demographics</i> is replaced by <i>HBCD General</i> with new tables. See <a href="#new-domain-hbcd-general">New Domain: HBCD General</a>.</li>
<li><b>Reprocessed:</b> updated pipeline versions, including Infant fMRIPrep and XCP-D. See <a href="#pipeline-derivative-updates">Pipeline &amp; Derivative Updates</a>.</li>
<li><b>Added processing:</b> New pipelines including HBCD-ECG and ModelArrayIO. See <a href="#pipeline-derivative-updates">Pipeline &amp; Derivative Updates</a>.</li>


<!-- T1w-only sessions at V04 and V06, ECG pipeline outputs, XCP-D ModelArrayIO outputs. See <a href="#additional-t1w-only-processing">T1w-only processing</a> and <a href="#derivative-availability-by-visit">Derivative Availability by Visit</a>.-->
<li><b>Naming changes:</b> new hash IDs for MRI derivatives, lower-case table names, etc. See <a href="#critical-name-changes">Critical Name Changes</a>.</li>
<li><b>Resolved issues & data improvements:</b> see <a href="resolved-issues.html">3.0 Resolved Known Issues &amp; Updates</a>.</li>
<li><b>Exclusion criteria:</b> see <a href="#exclusion-criteria-filters">Exclusion Criteria &amp; Filters</a>.</li>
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
<td>ModelArrayIO</td>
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
  <td rowspan="3"><strong>Structural & Functional MRI</strong></td>
  <td><strong>Infant fMRIPrep</strong></td>
  <td><code>25.2.0</code> &rarr; <code>26.0.1</code></td>
</tr>
  <td><strong>XCP-D</strong></td>
  <td><code>0.12.0</code> &rarr; <code>26.2.0</code></td>
</tr>
<tr>
  <td><strong>XCP-D ModelArrayIO</strong></td>
  <td><i>New for 3.0</i>: <a href="https://hbcd-cbrain-processing.readthedocs.io/release_3.0/modelarrayio.html#xcp-d-hash-modelarrayio"><code>26.0.0rc2</code></a></td>
</tr>
<tr>
  <td><strong>Diffusion MRI</strong></td>
  <td><strong>QSIRecon ModelArrayIO</strong></td>
  <td><i>New for 3.0</i>: <a href="https://hbcd-cbrain-processing.readthedocs.io/release_3.0/modelarrayio.html#qsirecon-modelarrayio"><code>26.0.0rc2</code></a></td></tr>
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

The table below summarizes the number of participants with available derivatives for each processing pipeline, by study visit. Note that derivatives folders containing different hash IDs represent distinct processing workflows. In addition, participants may be represented across multiple visits and pipelines, so a sum of counts across versions represents the total number of unique participant sessions across the study, not unique participants.

<!-- The &mdash; is displayed in cases where the processing workflow is not applicable: for example, Infant fMRIPrep run with M-CRIB-S for surface reconstruction (indicated by `hash-d902942d`) is only used for V02 data.  -->

<div id="deriv-counts" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Pipeline participant counts per visit</span>
    <a class="anchor-link" href="#deriv-counts" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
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
</div>

## Critical Name Changes
<div class="banner data-warning">
<span class="emoji"><i class="fas fa-exclamation-triangle"></i></span>
<span class="text">Users with existing scripts that reference derivative folder names, file names, or hash IDs from Release 2 should update these references when working with Release 3 data.</span>
</div>

In addition to the new and removed/replaced tables described in [New Datasets](#new-datasets), the following naming updates were made for 3.0.

##### Case Changes
All table names were updated to include only lower case letters. This impacted a subset of EEG and the majority of Imaging table names: see 2.1 and corresponding 3.0 table names in [3.0-Updated_Table_Names-Change_in_Case.csv](../resources/3.0-Updated_Table_Names-Change_in_Case.csv).

##### EEG
The `acq-eeg` label was added to HBCD-MADE `ERPSummaryStats` derivatives, so in addition to the changes to lower case, the file names from Release 2 → Release 3 are:

- `eeg_made_task-FACE_ERPSummaryStats` → `eeg_made_task-face_acq-eeg_erpsummarystats`     
- `eeg_made_task-MMN_ERPSummaryStats` → `eeg_made_task-mmn_acq-eeg_erpsummarystats`     
- `eeg_made_task-RS_ERPSummaryStats` → `eeg_made_task-rs_acq-eeg_erpsummarystats`   

##### XCP-D `seg-` changed to `atlas-`
XCP-D derivatives and thus the associated tabulated derivatives replaced the `seg-` label within filenames with `atlas-`, e.g.:

`img_xcpd_hash-{HASH}_space-fslr_seg-gordon_stat-alff_bold` &rarr; `img_xcpd_hash-{HASH}_space-fslr_atlas-gordon_stat-alff_bold`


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
<p>The table below summarizes the corresponding changes to derivative folder names between releases. Note that XCP-D derivative folder names include both the Infant fMRIPrep and XCP-D hash IDs, separated by a <code>+</code>, following the pattern <code>xcp_d-{Infant fMRIPrep hash}+{XCP-D hash}</code>.</p>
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
  <td rowspan="2"><strong>Infant fMRIPrep ("NiBabies")</strong></td>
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


## Resolved Known Issues & Updates

The full list of resolved known issues and data updates for Release 3.0, organized by domain and table/topic, is available on a separate page: **[3.0 Resolved Known Issues & Updates](resolved-issues.html)**.

## Exclusion Criteria & Filters
The following criteria determine which participants, visits, instrument records, variables, and values are included in the release.

<div id="participant-exclusions" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Participant Exclusions</span>
    <a class="anchor-link" href="#participant-exclusions" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content" markdown="1">
- Only CH profiles are included. Profiles with PSCID prefixes `PI`, `QI`, `XI`, or `YI` are excluded.
- Only participants with an `Active` status are included. A list of participants who withdrew consent to share data is available in the [HBCD Private Release Notes](https://hbcd-docs-private.lassoinformatics.com/#download).
- Multiple Birth and Postnatal Recruitment profiles are included selectively, based on profile cleanup procedures.
- Participants with a `Brain Rating` of `Abnormal` are excluded.
- No sites excluded (as of Release 2.0).
</div>

<div id="visit-exclusions" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Visit Exclusions</span>
    <a class="anchor-link" href="#visit-exclusions" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content" markdown="1">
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
</div>

<div id="instrument-exclusions" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Instrument Exclusions</span>
    <a class="anchor-link" href="#instrument-exclusions" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content" markdown="1">
The following instruments are excluded:

- Individual instrument records are excluded when the `Examiner` field for a REDCap survey is not set to `REDCap` (indicates that data were either modified between REDCap and LORIS or entered directly into LORIS).
- Participant & RA Feedback: `adm_cg_fb`, `adm_ra_fb`
- Urgent Events & Participant Alerts: `adm_fd_urgent`, `admin_alert`
</div>

<div id="variable-exclusions" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-info-circle"></i>
</span>
<span class="text-with-link">
    <span class="text">Variable & Value Exclusions</span>
    <a class="anchor-link" href="#variable-exclusions" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content" markdown="1">
The following variables and values are excluded:

- Informant (`informant`), Validity (`validity`), Duration (`duration`), and Window Difference (`window_difference`) fields.
- Open-text, descriptive, and line variables.
- Impossible values and extreme or outlier values identified based on defined ranges of acceptable values.
- Select item- and score-level fields, as specified for each instrument.
</div>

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

