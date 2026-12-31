See the [Tabulated Pipeline Derivatives](mri/tables/tabulated-derivatives.html) for the full list of pipeline tables (filter by pipeline name).

<p>
<div class="banner">
<span class="emoji"><i class="fa-regular fa-lightbulb"></i></span>
<span class="text"></span>
</div>
</p>

### <i class="fa fa-brain header-icon"></i> Imaging

<table class="compact-table-no-vertical-lines no-sort">
<thead>
<tr>
  <th>Data Type</th>
  <th>Description</th>
</tr>
</thead>
<tbody>
<tr>
  <td><strong><a href="mri/index.md#raw-mr-bids">Raw BIDS</a></strong></td>
  <td>Unprocessed images in BIDS format</td>
</tr>
<tr>
  <td><strong><a href="mri/index.md#derivatives">Derivatives</a></strong></td>
  <td>Outputs from processing pipelines (e.g., BIBSNet, Infant fMRIPrep, XCP-D, QSIPrep, QSIRecon, OSPREY)</td>
</tr>
</tbody>
</table>



- **[Raw BIDS](mri/index.md#raw-mr-bids)**: unprocessed images in BIDS format
- **[Derivatives](mri/index.md#derivatives)**: outputs from processing pipelines (e.g., BIBSNet, Infant fMRIPrep, XCP-D, QSIPrep, QSIRecon, OSPREY)


#### File-Based Data
- **[Raw BIDS](mri/index.md#raw-mr-bids)**: unprocessed images in BIDS format
- **[Derivatives](mri/index.md#derivatives)**: outputs from processing pipelines (e.g., BIBSNet, Infant fMRIPrep, XCP-D, QSIPrep, QSIRecon, OSPREY)
- **Tabular Imaging**: tabulated pipeline derivatives, scan-session questionnaires and technician forms, and quality-control metrics. 

<p>
<div class="banner">
<span class="emoji"><i class="fa-regular fa-lightbulb"></i></span>
<span class="text">See the <a href="mri/tables/tabulated-derivatives.html">Tabulated Imaging Pipeline Derivatives</a> for the full list of pipeline tables (filter by pipeline name).</span>
</div>
</p>

<div class="table-legend">
  <span class="legend-item">
    <span class="legend-swatch"></span>
    Tabulated pipeline derivatives
  </span>
</div>

<table class="compact-table-no-vertical-lines wide-name-col no-sort"> 
<thead>
<tr>
  <th>Modality</th>
  <th>Table</th>
  <th>Construct</th>
<th style="white-space: nowrap;">Table Name</th>
</tr>
</thead>
<tbody>
<tr class="pipeline-row">
<td rowspan="3"><strong>sMRI</strong></td>
<td class="pipeline-name">
<a href="mri/smri/#bibsnet">BIBSNet</a></td>
  <td>Brain ROI Volumes</td>
  <td style="white-space: nowrap;"><code>img_bibsnet_space-<span class="blue-text">{t1w|t2w}</span>_desc-aseg_volumes</code></td>
</tr>
<tr class="pipeline-row">
  <td class="pipeline-name"><a href="mri/smri/#mriqc">MRIQC</a></td>
  <td>Raw BIDS QC Metrics</td>
  <td style="white-space: nowrap;"><code>img_mriqc_<span class="blue-text">{t1w|t2w}</span></code></td>
</tr>
<tr>
  <td><a href="mri/qc/#brainswipes">BrainSwipes</a></td>
  <td>Manual QC</td>
  <td style="white-space: nowrap;">
  <code>img_brainswipes_xcpd_hash-364caa63+7a4c379b_t1w</code><br>
    <code>img_brainswipes_xcpd_hash-d902942d+7a4c379b_t2w</code><br>
  </td>
</tr>
<tr class="pipeline-row"> 
<td rowspan="3"><strong>fMRI</strong></td>
  <td class="pipeline-name"><a href="mri/fmri/#xcp-d">XCP-D</a></td>
  <td>Morph/fMRI metrics</td>
  <td style="white-space: nowrap;">
    <code>img_xcpd_hash-364caa63-7a4c379b_*</code><br>
    <code>img_xcpd_hash-d902942d-7a4c379b_*</code>
    </td>
</tr>
<tr class="pipeline-row">
  <td class="pipeline-name"><a href="mri/smri/#mriqc">MRIQC</a></td>
  <td>Raw BIDS QC Metrics</td>
  <td style="white-space: nowrap;"><code>img_mriqc_bold</code></td>
</tr>
<tr>
  <td><a href="mri/qc/#brainswipes">BrainSwipes</a></td>
  <td>Manual QC</td>
  <td style="white-space: nowrap;">
      <code>img_brainswipes_xcpd_hash-364caa63-7a4c379b_bold</code><br>
    <code>img_brainswipes_xcpd_hash-d902942d-7a4c379b_bold</code>
</td>
</tr>
<tr class="pipeline-row">
<td rowspan="2"><strong>dMRI</strong></td>
  <td class="pipeline-name"><a href="mri/dmri/#qsiprep">QSIPrep</a></td>
  <td>QSIPrep QC Metrics</td>
  <td style="white-space: nowrap;"><code>img_qsiprep_space-ACPC_desc-image_qc</code></td> 
</tr>
<tr class="pipeline-row">
  <td class="pipeline-name"><a href="mri/dmri/#qsirecon">QSIRecon</a></td>
  <td>QSIRecon Metrics</td>
  <td style="white-space: nowrap;"><code>img_qsirecon-*</code></td> 
</tr>
<tr class="pipeline-row">
<td rowspan="1"><strong>MRS</strong></td>
  <td class="pipeline-name"><a href="mri/mrs/#derivatives">OSPREY-BIDS</a></td>
  <td>Metabolites</td>
  <td style="white-space: nowrap;"><code>img_osprey_<span class="blue-text">{HERCULES|unedited}</span>_*</code></td>
</tr>
<tr>
<td rowspan="3"><strong>All</strong></td>
  <td><a href="mri/#mri-scanner-information">MRI Scanner Information</a></td>
  <td>Scanner information</td>
  <td style="white-space: nowrap;"><code>mri_gd_info</code></td>
</tr>
<tr>
  <td><a href="mri/mri-forms/#mri-scan-session-data-summary-forms">MRI Summary Forms</a></td>
  <td>Pre/Post-Scan Checklists</td>
  <td style="white-space: nowrap;"><code>mri_ra_chkl_scan</code>; <code>mri_ra_chkl_data</code></td>
</tr>
<tr>
  <td><a href="mri/mri-forms/#pre-scan-questionnaire">Pre-Scan Questionnaire</a></td>
  <td>Infant Sleep Environment</td>
  <td style="white-space: nowrap;"><code>mri_ra_prep</code></td>
</tr>
</tbody>
</table>