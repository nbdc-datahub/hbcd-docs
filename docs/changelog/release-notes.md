<style>
.wy-nav-content {
    width: 90% !important;
    max-width: 90% !important;
    flex-grow: 1 !important;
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

## Release 3.0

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

### 3.0 New Domain: HBCD General
Through Release 2.1, the Demographics domain included two tables containing derived participant information, *Visit Info* (visit-specific information) and *Basic Demographics* (general participant information derived from SED Demographics and administrative records). For Release 3.0, the Demographics domain has been renamed **HBCD General**, with information organized into static and dynamic tables:

- **Static Participant Information**: information that remains constant across visits, such as sex assigned at birth and race/ethnicity
- **Dynamic Participant Information**: information that may change over time and is therefore represented longitudinally

### 3.0 New Study Data

Release data now include the addition of the following measures, expanded data types, and/or versions:

<table class="table-no-vertical-lines">
<thead>
<tr>
<th width="35%">Domain</th>
<th>Measure</th>
</tr>
</thead>
<tbody>
</tr>
<tr>
<td rowspan="2">
<i class="fa fa-people-arrows table-icon-left"></i>
<a href="../../instruments/#behavior-caregiver-child-interaction">Behavior &amp; Child-Caregiver Interaction</a></td>
<td>MAPS-EASI- Toddler</td>
</tr>
<tr><td>Modified Checklist for Autism in Toddlers (MCHAT)</td></tr>

<tr>
<td>
<i class="fa fa-vial table-icon-left"></i>
<a href="../../instruments/#biospecimen-omics">Biospecimen & Omics</a></td>
<td>USDTL Blood Toxicology</td></tr>

<tr>
<td>
<i class="fa-solid fa-file-waveform table-icon-left"></i>
<a href="../../instruments/#eeg">EEG</a></td>
<td>HBCD ECG pipeline derivatives</td></tr>

<tr>
<td rowspan="3">
<i class="fa fa-brain table-icon-left"></i>
<a href="../../instruments/#imaging">Imaging</a></td>
<td>Source DICOMs for all imaging modalities</td>
</tr>
<tr><td><a href="https://modelarrayio.readthedocs.io/en/latest/">ModelArrayIO</a> outputs for XCP-D for efficient voxel-wise statistical modeling</td></tr>
<tr><td>Tabulated pipeline derivatives for QSIRecon</td></tr>

<tr>
<td rowspan="2">
<i class="fa-solid fa-puzzle-piece table-icon-left"></i>
<a href="../../instruments/#neurocognition-language">Neurocognition & Language</a></td>
<td>Deferred Imitation Task: Gong and Berry-Go-Round</td>
</tr>
<tr><td>MacArthur-Bates CDI-2 Language</td></tr>

<tr>
<td>
<i class="fa fa-microchip table-icon-left"></i>
<a href="../../instruments/#novel-technologies-wearable-sensors">Novel Technology & Wearable Sensors</a></td>
<td>GABI (infant heart rate) raw BIDS data</td>
</tr>

<tr>
<td rowspan="3">
<i class="fa fa-heart-pulse table-icon-left"></i>
<a href="../../instruments/#physical-health">Physical Health</a></td>
<td>Child Nutrition Questionnaire</td>
</tr>
<tr><td>PEDsQL</td></tr>
<tr><td>Med History V1 - addition of V06</td></tr>

<tr>
<td rowspan="2">
<i class="fas fa-city table-icon-left"></i>
<a href="../../instruments/#social-environmental-determinants">Social & Environmental Determinants</a></td>
<td>V6 Adult and V6 Child Demographics</td>
</tr>
<tr><td>Addition of Geocoded Linkage (GLED) from Home and Work Addresses</td></tr>

</tbody>
</table>

### 3.0 Updated Image Processing

In addition to the inclusion of more participant data, Release 3.0 also includes processed data for V04 and V06 sessions where only a T1w was acquired, as this age range does not require both T1w and T2w to produce high-quality processed outputs. All structural and functional MRI have also been reprocessed through updated versions of Infant fMRIPrep and XCP-D pipelines. As such, the hash IDs included in the derivative folder and file names as well as tabulated derivative files have been updated. The updated hash IDs are as follows: 


<table class="table-no-vertical-lines">
<thead>
<tr>
<th>Pipeline</th>
<th>2.0 Derivatives Folder Name</th>
<th>2.0 Pipeline Version</th>
<th>3.0 Derivatives Folder Name</th>
<th>3.0 Pipeline Version</th>
<th>Surface reconstruction</th>
</thead>
<tbody>
<tr>
<td rowspan="2">Infant fMRIPrep</td>
<td><code>nibabies-0f306a2f</code></td>
<td><code>nibabies-d902942d</code></td>
<td>M-CRIB-S</td>
</tr>
<tr>
<td><code>nibabies-d902942d</code></td>
<td><code>nibabies-364caa63</code></td>
<td><code></code></td>
<td>Infant FreeSurfer</td>
</tr>

<tr>
<td rowspan="2">XCP-D</td>
<td><code>xcp_d-0f306a2f+0ef9c88a</code></td>
<td><code>xcp_d-d902942d+7a4c379b</code></td>
<td>M-CRIB-S</td>
</tr>
<tr>
<td><code>xcp_d-d902942d+0ef9c88a</code></td>
<td><code>xcp_d-364caa63+7a4c379b</code></td>
<td><code></code></td>
<td>Infant FreeSurfer</td>
</tr>
</tbody>
</table>

### 3.0 Resolved Known Issues & Updates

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
<td>Reliability codes integrated into the primary coding dataset and no longer requires manual user generation (see <a href="https://docs.hbcdstudy.org/r2.1/instruments/bcgi/erica/#data-warning">2.1 data warning</a> for details).</td>
</tr>
<tr>
<td>FAD</td>
<td>Correct scores from <code>0</code> to null when there are fewer than 3 item responses (n=4, V06).</td>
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
<td>Set score of <code>0</code> to null for V03 participants with &lt;3 item responses (n=12) (<code>mh_cg_pms__cc__inf</code>).</td>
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
<td>When <code>c_ethanol_n</code> is 3 (Quantity Not Sufficient [QNS]), the corresponding <code>c_etoh_n</code> value is recoded to -999 to indicate that testing was not performed and no result is available.</td>
</tr>
<tr>
<td>Nails</td>
<td>Nail type is <code>4</code> (Unknown) in the main results table (<code>*_nails_results</code>) and should be obtained from the specimen table (<code>*_nails_type</code>).</td>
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
<td>Corrected Maternal Age at V01 in cases where value was <code>0</code> (n=14).</td>
</tr>
<tr>
<td>Static Participant Info</td>
<td>The <code>screen_race_multi__*</code> variables are almost entirely coded as '0' and should not be used for analysis. Users interested in race and ethnicity information should instead use the corresponding derived ACS race and ethnicity variable. Values will be corrected in a future release.</td>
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
<td>Add a table with scanner metadata extracted from raw BIDS JSON files for easier access.</td>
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
<td>Percentiles incorrectly converted for N=36 cases, resulting in values &gt;100 ('Adjusted Percentile' incorrectly parsed from 'Total Produced' instead of 'Total Produced Percentile-sex (adjusted)')</td>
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
<td>Resolved inconsistent scoring (item responses present, but score is null; all items null, but score is <code>0</code>.)</td>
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
<td>Roster was inappropriately collected at V02/V03 for all cohorts and should have been restricted to V02 PNRs and alternate caregiver cohorts; to be excluded.</td>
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


### OLD 3.0 Resolved Known Issues & Updates


##### Behavior &amp; Child-Caregiver Interaction

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th style="width: 20%; white-space: nowrap;">Measure</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>


<tr>
<td>ERICA</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Reliability codes are now included in the primary coding dataset; users no longer need to merge them manually. Invalid code values were excluded for 44 participants, and <code>b_raw</code> values were capped at 3.0 for 3 participants.</td>
</tr>
<tr>
<td>ERICA</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Added all age fields and <code>date_taken</code>; removed <code>locomotor_ability</code>.</td>
</tr>

<tr>
<td>MAPS-TL (&lt;1yr)</td>
<td><i class="fas fa-bug icon-bug"></i>
Corrected scoring for N=4 participants with no item responses from '0' to 'null.'
</td>
</tr>
<tr>
<td>MAPS-TL (Tod)</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Implemented pro-rated scoring for <code>mh_cg_mapdb__tod</code>, resolving missing scores for N=16 participants.</td>
</tr>
</tbody></table>

##### Biospecimens &amp; Omics

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th style="width: 20%; white-space: nowrap;">Measure</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Nails</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected nail type in main results table (<code>*_nails_results</code>) (formerly reported as 4 (Unknown)).
</td>
</tr>
</tbody></table>

##### EEG

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Age fields</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected chronological and adjusted age values for N=74 V03 sessions that fell outside the expected 3–9 month range.
</td>
</tr>
<tr>
<td>MADE v1.7.0</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
HBCD-MADE derivatives processed through updated version v1.7.0.</td>
</tr>
</tbody></table>

##### Imaging

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>dMRI metadata</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected <code>LargeDelta</code> and <code>SmallDelta</code> in metadata to reflect accurate model-specific rather than vendor-specific values.
</td>
</tr>
<tr>
<td>Run ID</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected <code>run-{X}</code> assignments so that they reflect chronological acquisition order.
</td>
</tr>

<tr>
<td>Raw QC Metrics</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Raw MR data QC metrics in raw BIDS SCANS TSV files are now combined into a single table across participants/sessions.</td>
</tr>

<tr>
<td>Scanner info</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Scanner information from raw BIDS SCANS TSV files is now consolidated across participants/sessions into <code>mri_gd_info</code></td>
</tr>

</tbody></table>

##### Neurocognition & Language

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Measure</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Bayley</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Removed participant data with invalid scores of <code>-9999</code>. 
</td>
</tr>
<tr>
<td>CDI</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected percentile calculations for N=36 cases in which 'Adjusted Percentile' had been incorrectly parsed from 'Total Produced' rather than 'Total Produced Percentile-sex (adjusted).'
</td>
</tr>
<tr>
<td>MLDS</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected implausible values (&gt;168 hours) in <code>ncl_ch_mlds_arr_hr_wk</code> resulting from data entry errors.
</td>
</tr>
</tbody></table>

##### ived
<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Maternal Age</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected Maternal Age at V01 values of 0 for N=14 participants.
</td>
</tr>

<tr>
<td>Static table</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected values for the <code>screen_race_multi__*</code> variables (formerly were almost entirely coded as '0').</td>
</tr>
<tr>
<td>TLFB</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Updated PNR data from TLFB versions 1/2 to version 3 specific to PNR.
</td>
</tr>

<!-- <tr>
<td>??</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Harmonized participant status and withdrawal fields.
</td>
</tr> -->
</tbody></table>

##### Physical Health
<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Anthropometrics</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected N=303 "unknown missing" adjusted age values associated with missing 'Date of Administration.'
</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected the data dictionary element <code>type_data</code> for <code>average_bmi</code> from <code>character</code> to <code>double</code>.</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Added sex-specific birth weight.
</td>
</tr>
<tr>
<td>BISQ-SF</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Added Infant Sleep (IS) sub-scale score to <code>ph_cg_bisq</code>.</td>
</tr>
<tr>
<td>Vision Screener</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Additional fields added to <code>ph_ch_vs</code> (2.1 release includes completion status and overall screening results).</td>
</tr>
</tbody></table>

##### Pregnancy &amp; Environmental Exposure
<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>EPDS</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected inconsistent scoring: (1) item responses present, but score null; (2) all items null, but score is <code>0</code>.</td>
</tr>
<tr>
<td>Healthv2 Preg</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Populated <code>pex_bm_healthv2_preg__exp__pnv_007__01</code> field for participants who reported stopping PNV.
</td>
</tr>
<tr>
<td>Healthv2 Preg</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected missing aspirin-use items (<code>pex_bm_healthv2_preg__exp__pnv_{011|012}</code>).
</td>
</tr>
<tr>
<td>PEX Health</td>
<td><i class="fa-solid fa-rotate icon-rotate"></i>
Standardized ICD code reporting for the <code>pex_bm_health*</code> tables and added corresponding names/labels.
</td>
</tr>
</tbody></table>

##### Social & Environmental Determinants

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Topic</th>
<th>Summary of Changes</th>
</tr>
</thead>
<tbody>
<tr>
<td>Demographics</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected roster to restrict to V02 PNR and alternate caregiver cohorts (excluding inappropriate collection at V02/V03).</td>
</tr>
<tr>
<td>eHITS</td>
<td><i class="fa-solid fa-bug icon-bug"></i>
Corrected scoring for participants missing all item responses, which had previously been incorrectly scored as 0.
</td>
</tr>
</tbody></table>


### 3.0 Exclusion Criteria & Filters
The following criteria determine which participants, visits, instrument records, variables, and values are included in the release.

##### Participants
- Only CH profiles are included. Profiles with PSCID prefixes `PI`, `QI`, `XI`, or `YI` are excluded.
- Only participants with an `Active` status are included. A list of participants who withdrew consent to share data is available in the [HBCD Private Release Notes](https://hbcd-docs-private.lassoinformatics.com/#download).
- Multiple Birth and Postnatal Recruitment profiles are included selectively, based on profile cleanup procedures.
- Participants with a `Brain Rating` of `Abnormal` are excluded.
- No sites are excluded as of Release 2.0.

##### Visits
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

##### Instruments
The following instruments are excluded:

- Individual instrument records are excluded when the `Examiner` field for a REDCap survey is not set to `REDCap` (indicates that data were either modified between REDCap and LORIS or entered directly into LORIS).
- Participant & RA Feedback: `adm_cg_fb`, `adm_ra_fb`
- Urgent Events & Participant Alerts: `adm_fd_urgent`, `admin_alert`

##### Variables & Values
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