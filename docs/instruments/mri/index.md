<!-- 3.0 NOTES: remove "(V06 data will be included in future releases)" -->

# Imaging Release Data & Protocols

HBCD includes magnetic resonance imaging (**MRI**) and spectroscopy (**MRS**) data acquired as part of a comprehensive pediatric neuroimaging protocol, meticulously designed to overcome technical challenges of imaging early in life. All modalities are acquired during visits V02, V03, V04, and V06 (V06 data will be included in future releases). 

**HBCD imaging protocols** and acquisition parameters are described in [Dean et al. 2024](https://doi.org/10.1016/j.dcn.2024.101452). The external [HBCD Study MRI Protocols](https://hbcdsequences.readthedocs.io) documentation provides full protocols, sequence installation, and operation instructions.

**Click the links below to view high-level summaries for each modality:**

- [**sMRI** — Structural MRI](smri.md)
- [**qMRI** — Quantitative MRI](qmri.md)
- [**fMRI** — Functional MRI](fmri.md)
- [**dMRI** — Diffusion MRI](dmri.md)
- [**MRS** — MR Spectroscopy](mrs.md)

**Related pages:**

- [**Quality Control**](qc.md) — HBCD MR quality control procedures
- [**Processing & Derivatives**](sfmri-processing.md) — structural and functional processing workflow
- [**Pre-Scan Questionnaire & Forms**](mri-forms.md)

## Release Data
MRI and MRS release data includes:

- **[Raw BIDS](#raw-mr-bids)**: Raw imaging/spectroscopy data in the standardized BIDS format
- **[Derivatives](#derivatives)**: Processed, analysis-ready imaging/spectroscopy pipeline outputs
- **[Tabular Imaging](../index.md#imaging-tabular-imaging)**: Questionnaires, technician forms from scan session, and tabulated pipeline derivatives

---

## Raw BIDS

<div id="bids-conversion" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
    <i class="fas fa-arrows-rotate"></i>
</span>
<span class="text-with-link">
    <span class="text">BIDS Conversion Procedures</span>
    <a class="anchor-link" href="#bids-conversion" title="Copy link">
    <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<p>For MRI, DICOM images are converted using an HBCD-customized version of <a href="https://github.com/rordenlab/dcm2niix">dcm2niix</a>. For MRS, vendor-specific formats (Siemens `.dat`, Philips data/list, GE P-file) are converted using <a href="https://github.com/DCAN-Labs/hbcd_mrs_to_nii_conversion">spec2nii v0.7.0</a>. Additional post-processing is performed for MRI to ensure consistency across vendors. This includes converting QALAS to five 3D NIfTI files (labeled by inversion time) and hardcoding missing or inconsistent metadata fields for various modalities as follows:</p>
<table class="compact-table-no-vertical-lines">
  <thead>
    <tr>
      <th>Field</th>
      <th>DWI <span style="font-weight:normal;">(Philips)</span></th>
      <th>EPI <span style="font-weight:normal;">(Philips)</span></th>
      <th>BOLD <span style="font-weight:normal;">(Philips)</span></th>
      <th>T1w <span style="font-weight:normal;">(Philips & GE)</span></th>
      <th>QALAS <span style="font-weight:normal;">(Philips, Siemens, GE)</span></th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><code>PhaseEncodingDirection</code></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
    </tr>
    <tr>
      <td><code>TotalReadoutTime</code></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
    </tr>
    <tr>
      <td><code>SliceTiming</code></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
    </tr>
    <tr>
      <td><code>{Small|Large}Delta</code></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
    </tr>
    <tr>
      <td><code>RepetitionTime</code></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
      <td style="text-align:center;">–</td>
    </tr>
    <tr>
      <td><code>T2Prep</code></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
    </tr>
    <tr>
      <td><code>InversionTime</code></td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;">–</td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;" aria-hidden="true"></i><span class="sr-only">Yes</span></td>
    </tr>
  </tbody>
</table>
</div>

<div id="acquisition-criteria" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-asterisk"></i>
</span>
<span class="text-with-link">
  <span class="text">Acquisition Criteria</span>
  <a class="anchor-link" href="#acquisition-criteria" title="Copy link">
  <i class="fa-solid fa-link"></i>
  </a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<p>Acquisition specs, extracted post-BIDS conversion from JSON metadata, must fall within the ranges specified below in order to be included in the release or any downstream pipeline processing. Note that inclusion criteria are typically defined as acceptable ranges rather than fixed values due to variations between scanner types.</p>
<table class="table-no-vertical-lines">
  <thead><tr> <th>Scan Type</th> <th>Repetition Time (TR)</th><th>Echo Time (TE)</th><th>Inversion Time (TI)</th><th>Slice Thickness</th><th>Number of Volumes</th></tr></thead>
<tbody>
<tr>
  <td>T1w</td>  <td>2.3 - 2.41</td><td>0.002 - 0.0035</td>  <td>1.06 - 1.1</td><td>0.8</td><td>NA</td>    
  </tr>  <tr><td>T2w</td><td>2.5 - 4.5</td><td>0.09 - 0.15</td><td>0.29 - 0.33</td><td>0.563 - 0.565</td><td>NA</td>  </tr>  
  <tr><td>MRS Localizer</td><td>2.5 - 4.5</td><td>0.09 - 0.15</td><td>0.29 - 0.33</td><td>0.563 - 0.565</td><td>NA</td>  </tr>   
  <tr><td>Diffusion</td><td>4.8</td><td>0.0880 - 0.0980</td><td>NA</td><td>1.7</td><td>≥ 90 (AP + PA)</td>    </tr>  
  <tr><td>EPI Fieldmap</td><td>8.4 - 9.2</td><td>0.064 - 0.0661</td><td>2</td><td>0.563 - 0.565</td><td>NA</td>  </tr>  
  <tr><td>Functional</td><td>1.725</td><td>0.0369 - 0.0371</td><td>NA</td><td>2</td><td>≥ 87 (~2.5 min)</td>     </tr>  
</tbody>
</table>
</div>

<p></p>

Each participant/session folder within `rawdata/` contains raw imaging data organized into modality-specific subfolders (`anat/`, `func/`, etc.), with filenames encoding acquisition details (task, direction, run, etc.).

<pre class="folder-tree">
<span><a href="../../../datacuration/overview/#filetrees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>

hbcd/
└── rawdata/
    └── sub-[ID]/
        └── ses-[V0X]/
            ├── anat/
            │   ├── *_<span class="var">{T1w|T2w}</span>.nii.gz                      <span class="hashtag"># Structural MRI T1w & T2w</span>
            │   ├── *_inv-<span class="var">{0-4}</span>_QALAS.nii.gz                <span class="hashtag"># Quantitative MRI (QALAS)</span>
            │   └── *_acq-mrsLoc<span class="var">{Ax|Cor}</span>_run-{X}_T2w.nii.gz <span class="hashtag"># MRS localizers</span>
            │
            ├── func/
            │   └── *_task-rest_dir-PA_run-{X}_bold.nii.gz  <span class="hashtag"># Resting-state fMRI runs</span>
            │
            ├── fmap/
            │   ├── *_dir-<span class="var">{AP|PA}</span>_run-{X}_epi.nii.gz        <span class="hashtag"># fMRI fieldmaps acquired AP/PA for each run</span>
            │   ├── *_acq-<span class="var">{anat|famp}</span>_run-{X}_TB1TFL.nii.gz <span class="hashtag"># qMRI Siemens B1+ fieldmaps</span>
            │   └── *_acq-<span class="var">{tr1|tr2}</span>_run-{X}_TB1AFI.nii.gz   <span class="hashtag"># qMRI GE/Philips B1+ fieldmaps</span>
            │
            ├── dwi/
            │   ├── *_dir-<span class="var">{AP|PA}</span>_run-{X}_dwi.nii.gz        <span class="hashtag"># Diffusion MRI</span>
            │   ├── *_dir-<span class="var">{AP|PA}</span>_run-{X}_dwi.bval
            │   ├── *_dir-<span class="var">{AP|PA}</span>_run-{X}_dwi.bvec
            │   └── *_dir-<span class="var">{AP|PA}</span>_run-{X}_sbref.nii.gz
            │
            └── mrs/ <span class="hashtag"># MRS raw data (acquired via shortTE and HERCULES)</span>
                ├── *_acq-<span class="var">{shortTE|hercules}</span>_run-{X}_svs.nii.gz    <span class="hashtag"># Spectroscopy (SVS)</span>
                └── *_acq-<span class="var">{shortTE|hercules}</span>_run-{X}_ref.nii.gz    <span class="hashtag"># Reference scans</span>
</pre>


## Derivatives

Processed pipeline outputs are organized under specific folders named by processing pipeline as follows. See modality-specific subpages for details. Hash suffixes in folder names (e.g., `0f306a2f`) distinguish separate processing runs of the same pipeline; where two exist, check the exclusion note below before choosing which data to use for analyses.

<pre class="folder-tree">
hbcd/
└── derivatives/
    │ <span class="hashtag"># Structural & functional pipelines</span>
    ├── bibsnet/
    ├── bme_x/
    ├── freesurfer-0f306a2f/
    ├── freesurfer-2afa9081/    
    ├── mcribs-0f306a2f/
    ├── mriqc/
    ├── nibabies-0f306a2f/
    ├── nibabies-2afa9081/
    ├── xcp_d-0f306a2f+0ef9c88a/
    ├── xcp_d-2afa9081+0ef9c88a/
    │   
    │ <span class="hashtag"># Quantitative MRI</span>
    ├── qmri_postproc/
    ├── symri/
    │
    │ <span class="hashtag"># Diffusion MRI</span>
    ├── qsiprep/
    ├── qsirecon/
    ├── qsirecon-DIPYDKI/
    ├── qsirecon-DSIStudio/
    ├── qsirecon-TORTOISE_model-MAPMRI/
    ├── qsirecon-TORTOISE_model-tensor/
    │
    │ <span class="hashtag"># MRS</span>
    └── osprey/
</pre>

### Derivatives Available Per Visit

Below are the number of participants available per visit/session, by pipeline.

<table class="compact-table-no-vertical-lines" width="100%">
<thead>
<tr>
  <th>Modality</th>
  <th>Pipeline</th>
  <th>Derivatives Folder</th>
  <th>V02</th>
  <th>V03</th>
  <th>V04</th>
  <th>Total</th>
</tr>
</thead>
<tbody>

<!-- Structural MRI -->
<tr>
  <td rowspan="5"><strong>Structural MRI</strong></td>
  <td>BIBSNet</td>
  <td><code>bibsnet</code></td>
  <td>1902</td>
  <td>889</td>
  <td>382</td>
  <td>3173</td>
</tr>
<tr>
  <td>BME-X</td>
  <td><code>bme_x</code></td>
  <td>1987</td>
  <td>884</td>
  <td>374</td>
  <td>3245</td>
</tr>
<tr>
  <td rowspan="2">FreeSurfer</td>
  <td><code>freesurfer-0f306a2f</code></td>
  <td>1576</td>
  <td>NA</td>
  <td>NA</td>
  <td>1576</td>
</tr>
<tr>
  <td><code>freesurfer-2afa9081</code></td>
  <td>598</td>
  <td>366</td>
  <td>138</td>
  <td>1102</td>
</tr>
<tr>
  <td>M-CRIB-S</td>
  <td><code>mcribs-0f306a2f</code></td>
  <td>1576</td>
  <td>NA</td>
  <td>NA</td>
  <td>1576</td>
</tr>

<!-- Quantitative MRI -->
<tr>
  <td rowspan="2"><strong>Quantitative MRI</strong></td>
  <td>qMRI-PostProc</td>
  <td><code>qmri_postproc</code></td>
  <td>948</td>
  <td>422</td>
  <td>948</td>
  <td>2318</td>
</tr>
<tr>
  <td>SyMRI</td>
  <td><code>symri</code></td>
  <td>1030</td>
  <td>432</td>
  <td>135</td>
  <td>1597</td>
</tr>

<!-- Structural & Functional MRI -->
<tr>
  <td rowspan="3"><strong>Structural &amp; Functional MRI</strong></td>
  <td>MRIQC</td>
  <td><code>mriqc</code></td>
  <td>2036</td>
  <td>909</td>
  <td>387</td>
  <td>3332</td>
</tr>
<tr>
  <td rowspan="2">Infant fMRIPrep</td>
  <td><code>nibabies-0f306a2f</code></td>
  <td>1483</td>
  <td>NA</td>
  <td>NA</td>
  <td>1483</td>
</tr>
<tr>
  <td><code>nibabies-2afa9081</code></td>
  <td>454</td>
  <td>359</td>
  <td>134</td>
  <td>947</td>
</tr>

<!-- Functional MRI -->
<tr>
  <td rowspan="2"><strong>Functional MRI</strong></td>
  <td rowspan="2">XCP-D</td>
  <td><code>xcp_d-0f306a2f+0ef9c88a</code></td>
  <td>1442</td>
  <td>NA</td>
  <td>NA</td>
  <td>1442</td>
</tr>
<tr>
  <td><code>xcp_d-2afa9081+0ef9c88a</code></td>
  <td>442</td>
  <td>355</td>
  <td>124</td>
  <td>921</td>
</tr>

<!-- Diffusion MRI -->
<tr>
  <td rowspan="6"><strong>Diffusion MRI</strong></td>
  <td>QSIPrep</td>
  <td><code>qsiprep</code></td>
  <td>1595</td>
  <td>729</td>
  <td>140</td>
  <td>2464</td>
</tr>
<tr>
  <td rowspan="5">QSIRecon</td>
  <td><code>qsirecon</code></td>
  <td>1595</td>
  <td>729</td>
  <td>139</td>
  <td>2463</td>
</tr>
<tr>
  <td><code>qsirecon-DIPYDKI</code></td>
  <td>1595</td>
  <td>729</td>
  <td>139</td>
  <td>2463</td>
</tr>
<tr>
  <td><code>qsirecon-DSIStudio</code></td>
  <td>1595</td>
  <td>729</td>
  <td>139</td>
  <td>2463</td>
</tr>
<tr>
  <td><code>qsirecon-TORTOISE_model-MAPMRI</code></td>
  <td>1595</td>
  <td>729</td>
  <td>139</td>
  <td>2463</td>
</tr>
<tr>
  <td><code>qsirecon-TORTOISE_model-tensor</code></td>
  <td>1595</td>
  <td>728</td>
  <td>139</td>
  <td>2462</td>
</tr>

<!-- Magnetic Resonance Spectroscopy -->
<tr>
  <td><strong>MRS</strong></td>
  <td>Osprey</td>
  <td><code>osprey</code></td>
  <td>926</td>
  <td>405</td>
  <td>118</td>
  <td>1449</td>
</tr>
</tbody>
</table>

### Processed Data Exclusion/Removal

<!-- <div id="deriv-exclusions" class="banner" onclick="toggleCollapse(this)">
  <span class="emoji"><i class="fa-solid fa-circle-info"></i></span>
  <span class="text-with-link">
  <span class="text">Processed Data Exclusion/Removal</span>
  <a class="anchor-link" href="#deriv-exclusions" title="Copy link">
  <i class="fa-solid fa-link"></i>
  </a>
  </span>
  <span class="arrow">▸</span>
</div>
<div class="collapsible-content"> -->
<p>
Structural and functional MRI derivatives with an average BrainSwipes QC score < 0.5 were flagged for expert manual review. Session data with confirmed severe structural issues were excluded from the release, including structural/functional pipelines outlined <a href="sfmri-processing/#multistep-processing-workflow">here</a>, Osprey (MRS), and qMRI-PostProc. Sessions flagged for functional issues ONLY (at least one severely failing BOLD run) were only removed from Infant fMRIPrep and XCP-D derivatives. </p>
<p><b>Note that V02 sessions processed using Infant FreeSurfer (<code>hash-2afa9081</code>) for surface reconstruction should not be used for analysis - <a href="fmri/#data-warning">see Data Warning</a>.</b></p>
<p>
The table below reports the percentage of session folders removed due to QC failures for each visit. Total is the sum of the structural and functional exclusions.
</p>
<table class="table-no-vertical-lines">
<tfoot><tr><td colspan="5"><b>*</b> Structural QC passed; one or more BOLD runs failed QC</td></tr></tfoot>
<thead>
<tr><th>Visit</th><th>Surface Reconstruction Workflow</th><th>Structural Exclusions (%)</th><th>Functional Exclusions (%)*</th><th>Total</th></tr>
</thead>
<tbody>
<tr><td>V02</td><td>M-CRIB-S</td><td>3%</td><td>16%</td><td>19%</td></tr><tr><td>V02</td><td>Infant FreeSurfer</td><td>19%</td><td>30%</td><td>49%</td></tr><tr><td>V03</td><td>Infant FreeSurfer</td><td>3%</td><td>3%</td><td>6%</td></tr><tr><td>V04</td><td>Infant FreeSurfer</td><td>0%</td><td>3%</td><td>3%</td></tr>
</tbody></table>
<!-- </div> -->
