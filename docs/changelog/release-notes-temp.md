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

### 3.0 Resolved Known Issues & Updates


<!-- BEGIN KNOWN_ISSUES_TABLE -->
##### All Data

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Implausible GA</td>
<td>A small subset of participants have implausible <code>gestational_age</code> (V01 only) values for one or more instrument. Until corrected, review GA distribution to exclude outliers from analysis (should be positive and generally &lt; 45 weeks).</td>
</tr>
<tr>
<td>Incorrect JSONs</td>
<td>Metadata field values were corrected for several instruments, but are not yet corrected in the JSON files. IN PARTICULAR, PLEASE CHECK <code>type_data</code> CAREFULLY as an incorrect data type may impact analyses. Impacted instruments include: <strong>APA 1/2</strong>, <strong>Bayley-4</strong>, and <strong>EEG Form-2</strong>. See details in <a href="https://hbcd-docs-internal.readthedocs.io/latest/changelog/versions/BR2X/BR21.3/#data-dictionary-updates">Release Notes</a>.</td>
</tr>
</tbody></table>


##### Behavior &amp; Child-Caregiver Interaction

<table class="compact-table-no-vertical-lines">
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
<td>Add all age and <code>date_taken</code> fields (currently excluded due to use of coding rather than visit dates).</td>
</tr>
<tr>
<td>ERICA</td>
<td>Reliability codes integrated into the primary coding dataset and no longer requires manual user generation (see <a href="https://docs.hbcdstudy.org/r2.1/instruments/bcgi/erica/#data-warning">2.1 data warning</a> for details).</td>
</tr>
<tr>
<td>FAD</td>
<td>N=4 V06 participants with &lt;3 item responses are incorrectly scored as <code>0</code>; set values to null prior to analysis.</td>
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
<td>Addition of the MAPS-EASI- Toddler</td>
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
<td>Pro-rated scoring for <code>mh_cg_mapdb__tod</code> not yet implemented; N=16 participants missing scores.</td>
</tr>
<tr>
<td>MAPS-TL, ecPROMIS</td>
<td>Shift item values to start with value of 1 instead of 0 for normalization.</td>
</tr>
<tr>
<td>MCHAT</td>
<td>Addition of the Modified Checklist for Autism in Toddlers</td>
</tr>
<tr>
<td>ecPROMIS CC</td>
<td>Set score of <code>0</code> to null for V03 participants with &lt;3 item responses (n=12) (<code>mh_cg_pms__cc__inf</code>).</td>
</tr>
</tbody></table>


##### Biospecimens &amp; Omics

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Nails</td>
<td>Nail type is <code>4</code> (Unknown) in the main results table (<code>*_nails_results</code>) and should be obtained from the specimen table (<code>*_nails_type</code>).</td>
</tr>
</tbody></table>


##### EEG

<table class="compact-table-no-vertical-lines">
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
<td>HBCD-MADE derivatives processed through updated version v1.7.0</td>
</tr>
</tbody></table>


##### HBCD General

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>FamilyPregnacyID</td>
<td><code>FamilyPregnacyID</code> added to Static table (<code>par_gd_stc_family_preg_id</code>) to denote the family pregnancy based on pregnancies tied to the biological mother.</td>
</tr>
<tr>
<td>MAV01</td>
<td>N=14 participants have a Maternal Age at V01 of 0; exclude these values from analyses until corrected.</td>
</tr>
<tr>
<td>Static Participant Info</td>
<td>The <code>screen_race_multi__*</code> variables are almost entirely coded as '0' and should not be used for analysis. Users interested in race and ethnicity information should instead use the corresponding derived ACS race and ethnicity variable. Values will be corrected in a future release.</td>
</tr>
</tbody></table>


##### MRI

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Anat-only</td>
<td>Addition of processed derivatives for all MRI sessions missing functional data (with high quality anatomical data present).</td>
</tr>
<tr>
<td>ModelArrayIO</td>
<td>Addition of <a href="https://modelarrayio.readthedocs.io/en/latest/">ModelArray</a> outputs derived from XCP-D and QSIRecon.</td>
</tr>
<tr>
<td>QSIRecon</td>
<td>Provide tabulated QSIRecon derivatives.</td>
</tr>
<tr>
<td>Scanner info</td>
<td>Add a table with scanner metadata extracted from raw BIDS JSON files for easier access.</td>
</tr>
<tr>
<td>Source DICOMs</td>
<td>Add source DICOMs for all imaging modalities.</td>
</tr>
<tr>
<td>XCP-D</td>
<td>New XCP-D pipeline outputs (processed with version 26.2.0) and updated hashes as a result.</td>
</tr>
<tr>
<td>fmap QC</td>
<td>Frames containing line artifacts are removed from functional raw BIDS fmap files (in cases where the fmap file passes QC and is therefore used for data processing). Removed frames are documented in the relevant field map sidecar JSONs for which frame removal occurred. Three additional raw data QC fields used to identify frames to remove are now documented in the scans TSV metadata files (see fields containing <code>line2_*</code>). Finally, impacted sessions have been reprocessed post-frame removal.</td>
</tr>
</tbody></table>


##### Neurocognition &amp; Language

<table class="compact-table-no-vertical-lines">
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
<td>Addition of the MacArthur-Bates CDI-2 Language</td>
</tr>
<tr>
<td>Deferred Imitation</td>
<td>Addition of instrument: Deferred Imitation Task: Gong and Berry-Go-Round</td>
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
<td>Replace values of 0 with null for items with non-responses and blank corresponding raw and t-score field values (including 'Notes' field).</td>
</tr>
<tr>
<td>Vineland</td>
<td>The Coping Skills, Domestic, and Written subscales are not administered at V05 because children are too young. However, for some participants, the missing reason is incorrectly coded as "Logic skipped" or "Unknown" in the shadow matrix. In addition, the age of one child is outside of the valid bounds for V05.</td>
</tr>
</tbody></table>


##### Novel Tech &amp; Wearable Sensors

<table class="compact-table-no-vertical-lines">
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
<td>TBD</td>
<td>TBD</td>
</tr>
</tbody></table>


##### Physical Health

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Anthropometrics</td>
<td>Inclusion of <code>average_bmi</code>, <code>bmi_for_length_girls_z_score</code>, and <code>bmi_for_length_boys_z_score</code> fields.</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td>Filter ranges will be updated to be visit-specific as current ranges allow biologically implausible values (see <a href="https://docs.hbcdstudy.org/latest/instruments/physhealth/growth/#warning">Range Checks</a>).</td>
</tr>
<tr>
<td>Anthropometrics</td>
<td>Convert implausible z scores outside of range +/-4 to null.</td>
</tr>
<tr>
<td>Child Nutrition</td>
<td>Addition of the Child Nutrition Questionnaire.</td>
</tr>
<tr>
<td>Med History V1</td>
<td>Addition of V06</td>
</tr>
<tr>
<td>PEDsQL</td>
<td>Addition of the PEDsQL</td>
</tr>
<tr>
<td>ecPROMIS-PAGS</td>
<td>Text entered in score fields when scores are missing moved to the corresponding notes fields.</td>
</tr>
</tbody></table>


##### Pregnancy &amp; Environmental Exposure

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>EPDS</td>
<td>Inconsistent scoring: (1) item responses present, but score is null (N=1); (2) all items null, but score is <code>0</code> (N≥3).</td>
</tr>
</tbody></table>


##### Social &amp; Environmental Determinants

<table class="compact-table-no-vertical-lines">
<thead>
<tr><th>Table/Topic</th><th>Summary</th></tr>
</thead>
<tbody>

<tr>
<td>Demographics</td>
<td>Add household roster fields capturing the sex of listed individuals (adult &amp; child tables).</td>
</tr>
<tr>
<td>Demographics</td>
<td>Relationship status was inappropriately collected at V02/V03 for all cohorts and should have been restricted to cases where there was a change in caregiver (i.e. only Alternative Caregiver cohorts should have this field populated). Data for non-ACG cohorts to be excluded.</td>
</tr>
<tr>
<td>Demographics</td>
<td>Addition of V6 Adult and V6 Child Demographics</td>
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
<td>Incarceration</td>
<td>Addition of the Incarceration Questionnaire</td>
</tr>
<tr>
<td>PROMIS</td>
<td>Score field names updated to distinguish between PSS4 (0–4) and PES (1–5) scales. PSS4: <code>total_score</code> → <code>pss4_total_score</code>; PES raw score: <code>total_raw_score</code> → <code>pes_total_raw_score</code>; PES T-score: <code>scale_score</code> → <code>pes_scale_t_score</code>.</td>
</tr>
<tr>
<td>TIC Questionnaire</td>
<td>Addition of TIC Questionnaire table</td>
</tr>
<tr>
<td>eHITS</td>
<td>Participants missing all item responses are incorrectly scored as <code>0</code>; set values to null prior to analysis.</td>
</tr>
<tr>
<td>eHITS</td>
<td>Sum score of null instead of 25 in cases where all items have score of 5.</td>
</tr>
</tbody></table><!-- END KNOWN_ISSUES_TABLE -->
