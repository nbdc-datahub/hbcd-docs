<style>
.wy-nav-content {
    width: 90% !important;
    max-width: 90% !important;
    /* flex-grow: 1 !important; */
}
</style>

# Pre-Scan Questionnaire & MRI Summary Forms


## MRI Scanner Information

<table class="table-no-vertical-lines readme-intro">
<tbody>
<tr><td>Name</td><td>MRI Scanner Information</td><tr>
<tr><td>Table Name</td><td><code>mri_gd_info</code></td><tr>
<tr><td>Construct</td><td>Scanner Information</td><tr>
<tr><td>Type</td><td>Derived Data</td><tr>
</tbody>
</table>

MRI scanner information is now provided in a single location, combined across participants within the `mri_gd_info` table. This includes scanner manufacturer, model, software, and serial_number. This data is sourced from the raw BIDS data, where scanner information is stored within imaging file JSONs and the session-level SCANS TSV files.

---

## MRI Scan Session & Data Summary Forms

{{ readme_summary(instruments.mri_forms) }}
{{ alert_warning(instruments.mri_forms) }}
{{ data_warning(instruments.mri_forms) }}
{{ issues_banner() }}

---

<!-- - **Session Summary:** Date of acquisition, candidate age, window difference (± days), adjusted chronological age
- **Participant Information:** Scheduled scan time, repeated visit, family arrival time
- **Family Preparation (Pre-Visit):** MRI sound exposure, sleep practice, medications in the past 24 hours
- **Travel to Visit:** Transportation method, whether the baby fell asleep in the car
- **Preparation at Scan Site:** Sleep location, lighting and sounds, feeding before the scan, caregiver soothing methods, scan materials
- **Sleep Information:** Time to fall asleep, time first asleep, initial sleep position
- **Transfer to Scanner:** Transfer method, whether the child woke during transfer -->

{{ instrument_description(instruments.mri_forms) }}

---

## Pre-Scan Questionnaire

{{ readme_summary(instruments.prescan_q) }}
{{ alert_warning(instruments.prescan_q) }}
{{ data_warning(instruments.prescan_q) }}
{{ issues_banner() }}

---

{{ instrument_description(instruments.prescan_q) }}







<!-- <table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>Item</th>
<th>Description</th>
<th>Response Options
<span class="subtle">( &nbsp;<i class="fa fa-square-check" style="color:#00aeae"></i>
  = Select all that apply )</span></th>
</tr>
</thead>
<tbody>
<tr>
<td><code>s1_bsi_002*</code></td>
<td>Typical sleep routine</td>
<td><i class="fa fa-square-check" style="color: #00aeae; margin-right: 0.5em"></i> Bottle feeding; Breast feeding; Bath; Reading; Other</td>
</tr>
<tr>
<td><code>s1_bsi_003*</code></td>
<td>Time to fall asleep at bedtime</td>
<td><i>(Free text)</i></td>
</tr>
<tr>
<td><code>s1_bsi_004*</code></td>
<td>Usual start time of longest naps</td>
<td><i>(Free text)</i></td>
</tr>
<tr>
<td><code>s1_slp_001</code></td>
<td>If skipping nap before visit helps</td>
<td>Yes / No</td>
</tr>
<tr>
<td><code>s1_slp_002</code></td>
<td>Length of bedtime routine</td>
<td>0–5, 5–10, ... 45–60 min; 1+ hr; No routine</td>
</tr>
<tr>
<td><code>s1_slp_003</code></td>
<td>Length of nap routine</td>
<td>0–5, 5–10, ... 45–60 min; 1+ hr; No routine</td>
</tr>
<tr>
<td><code>s1_slp_004</code></td>
<td>Time to sleep after bedtime routine</td>
<td>0–5, 5–10, ... 45–60 min; 1+ hr; No routine</td>
</tr>
<tr>
<td><code>s1_slp_005</code></td>
<td>Typical sleep duration</td>
<td>0-30, 30-60 min; 1-2 hr; 2+ hrs</td>
</tr>
<tr>
<td><code>s1_slp_006</code></td>
<td>Consistency of nap/sleep schedule</td>
<td>Very; Somewhat; Not consistent; No sleep schedule</td>
</tr>
<tr>
<td><code>s1_slp_007*</code></td>
<td>What helps child sleep</td>
<td><i class="fa fa-square-check" style="color: #00aeae; margin-right: 0.5em"></i> Playtime; Breast and/or bottle feeding; Eating/drinking; Other</td>
</tr>
<tr>
<td><code>s1_sls_001*</code></td>
<td>Social</td>
<td>Alone; With mother; With sibling; Other</td>
</tr>
<tr>
<td><code>s1_sls_002*</code></td>
<td>Bed</td>
<td>Crib; Bassinet; Dock-a-tot; In bed; Other</td>
</tr>
<tr>
<td><code>s1_sls_003*</code></td>
<td>Lighting</td>
<td>Dimmed lights; Night light; Dark</td>
</tr>
<tr>
<td><code>s1_sls_004*</code></td>
<td>Noise level</td>
<td>Noisy; Moderate; Quiet</td>
</tr>
<tr>
<td><code>s1_sls_005*</code></td>
<td>Soothing sounds</td>
<td>White noise; Sing lullabies; Listen to music</td>
</tr>
<tr>
<td><code>s1_sls_006*</code></td>
<td>Sleep aids</td>
<td>Stuffed toy; Pacifier; Weighted blanket; Other</td>
</tr>
<tr>
<td><code>s1_sls_007</code></td>
<td>Comfort preference</td>
<td>Wrapped or free arms/legs</td>
</tr>
<tr>
<td><code>s1_sls_008*</code></td>
<td>Sleep position</td>
<td>Supine; Prone; Side</td>
</tr>
<tr>
<td><code>s1_soa_001</code></td>
<td>Curious in new settings</td>
<td>Always; Sometimes; Never</td>
</tr>
<tr>
<td><code>s1_soa_002</code></td>
<td>Comfortable sleeping in new settings</td>
<td>Always; Sometimes; Never</td>
</tr>
<tr>
<td><code>s1_soa_003</code></td>
<td>Comfortable sleeping alone</td>
<td>Always; Sometimes; Never</td>
</tr>
<tr>
<td><code>s1_soa_004</code></td>
<td>Wakes easily to light or sound</td>
<td>Always; Sometimes; Never</td>
</tr>
<tr>
<td><code>s1_soa_005</code></td>
<td>Fusses during sleep</td>
<td>Always; Sometimes; Never</td>
</tr>
<tr>
<td><code>s1_soa_006</code></td>
<td>Easily opens up to new people</td>
<td>Always; Sometimes; Never</td>
</tr>
</tbody>
</table>
 -->
