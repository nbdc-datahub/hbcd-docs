# MR Protocols & Release Data

## MR Protocols
HBCD includes magnetic resonance imaging (**MRI**) and spectroscopy (**MRS**) data acquired as part of a comprehensive pediatric neuroimaging protocol, meticulously designed to overcome technical challenges of imaging early in life. All modalities are acquired during visits V02-V04, V06, V08, and V10-V14.

HBCD Study MRI protocols and acquisition parameters are described in <a href="https://doi.org/10.1016/j.dcn.2024.101452">Dean et al. 2024</a>. See the external [HBCD Study MRI Protocols](https://hbcdsequences.readthedocs.io) documentation for full protocols, sequence installation, and operation instructions.       

**Click the links below to view high-level summaries for each modality:**

- [**sMRI** — Structural MRI](smri.md)
- [**qMRI** — Quantitative MRI](qmri.md)
- [**fMRI** — Functional MRI](fmri.md)
- [**dMRI** — Diffusion MRI](dmri.md)
- [**MRS** — MR Spectroscopy](mrs.md)

## Release Data

MRI and MRS release data includes:

- **[Raw BIDS](#raw-mr-bids)**: Raw imaging/spectroscopy data in the standardized BIDS format
- **[Derivatives](#derivatives)**: Processed, analysis-ready imaging/spectroscopy pipeline outputs
- **[Tabular Imaging](../index.md#imaging)**: Questionnaires, technician forms from scan session, and tabulated pipeline derivatives

## Raw MR BIDS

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
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td></td> <td></td>
    </tr>
    <tr>
      <td><code>TotalReadoutTime</code></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
      <td></td> <td></td>
    </tr>
    <tr><td><code>SliceTiming</code></td><td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td><td></td><td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td><td></td> <td></td></tr>
    <tr><td><code>{Small|Large}Delta</code></td><td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td><td></td> <td></td><td></td><td></td></tr>
    <tr><td><code>RepetitionTime</code></td> <td></td> <td></td> <td></td><td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td><td></td>    </tr>
      <tr>      <td><code>T2Prep</code></td><td></td> <td></td> <td></td> <td></td> <td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>
    </tr>      <tr><td><code>InversionTime</code></td><td></td><td></td><td></td><td></td><td style="text-align:center;"><i class="fa-solid fa-check" style="color:green;"></i></td>    </tr>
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
<span><a href="../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>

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
            └── mrs/ <span class="hashtag"># Acquired via shortTE and HERCULES</span>
                ├── *_acq-<span class="var">{shortTE|hercules}</span>_run-{X}_svs.nii.gz    <span class="hashtag"># Spectroscopy (SVS)</span>
                └── *_acq-<span class="var">{shortTE|hercules}</span>_run-{X}_ref.nii.gz    <span class="hashtag"># Reference scans</span>
</pre>

## Derivatives

Processed pipeline outputs are organized under specific folders named by processing pipeline as follows. See modality-specific subpages for details.


<pre class="folder-tree">
hbcd/
└── derivatives/
    │ <span class="hashtag"># Structural & functional pipelines</span>
    ├── bibsnet/
    ├── bme_x/
    ├── freesurfer-d902942d/
    ├── freesurfer-364caa63/    
    ├── mcribs-d902942d/
    ├── mriqc/
    ├── nibabies-d902942d/
    ├── nibabies-364caa63/
    ├── xcp_d-d902942d+7a4c379b/
    ├── xcp_d-364caa63+7a4c379b/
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
  <th>V06</th>
</tr>
</thead>
<tbody>

<!-- Structural MRI -->
<tr>
  <td rowspan="5"><strong>Structural MRI</strong></td>
  <td>BIBSNet</td>
  <td><code>bibsnet</code></td>
<td>3374</td>
<td>1855</td>
<td>1119</td>
<td>362</td>
</tr>
<tr>
  <td>BME-X</td>
  <td><code>bme_x</code></td>
<td>3300</td>
<td>1685</td>
<td>1003</td>
<td>306</td>
</tr>
<tr>
  <td rowspan="2">FreeSurfer</td>
  <td><code>freesurfer-364caa63</code></td>
<td>1313</td>
<td>1258</td>
<td>1060</td>
<td>310</td>
</tr>
<tr>
<td><code>freesurfer-d902942d</code></td>
<td>2926</td>
<td>NA</td>
<td>NA</td>
<td>NA</td>
</tr>
<tr>
  <td>M-CRIB-S</td>
  <td><code>mcribs-d902942d</code></td>
<td>2922</td>
<td>NA</td>
<td>NA</td>
<td>NA</td>
</tr>

<!-- Quantitative MRI -->
<tr>
  <td rowspan="2"><strong>Quantitative MRI</strong></td>
  <td>qMRI-PostProc</td>
  <td><code>qmri_postproc</code></td>
<td>1433</td>
<td>830</td>
<td>418</td>
<td>110</td>
</tr>
<tr>
  <td>SyMRI</td>
  <td><code>symri</code></td>
<td>1591</td>
<td>874</td>
<td>513</td>
<td>173</td>
</tr>
<!-- Structural & Functional MRI -->
<tr>
  <td rowspan="3"><strong>Structural &amp; Functional MRI</strong></td>
  <td>MRIQC</td>
  <td><code>mriqc</code></td>
<td>3542</td>
<td>1882</td>
<td>1123</td>
<td>365</td>
</tr>
<tr>
  <td rowspan="2">Infant fMRIPrep</td>
<td><code>nibabies-364caa63</code></td>
<td>1315</td>
<td>1261</td>
<td>1060</td>
<td>309</td>
</tr>
<tr>
  <td><code>nibabies-d902942d</code></td>
<td>2941</td>
<td>NA</td>
<td>NA</td>
<td>NA</td>
</tr>

<!-- Functional MRI -->
<tr>
  <td rowspan="2"><strong>Functional MRI</strong></td>
  <td rowspan="2">XCP-D</td>
  <td><code>xcp_d-364caa63+7a4c379b</code></td>
<td>987</td>
<td>923</td>
<td>676</td>
<td>188</td>
</tr>
<tr>
  <td><code>xcp_d-d902942d+7a4c379b</code></td>
<td>2212</td>
<td>NA</td>
<td>NA</td>
<td>NA</td>
</tr>


<!-- Diffusion MRI -->
<tr>
  <td rowspan="6"><strong>Diffusion MRI</strong></td>
  <td>QSIPrep</td>
  <td><code>qsiprep</code></td>
<td>2646</td>
<td>1387</td>
<td>686</td>
<td>160</td>
</tr>
<tr>
  <td rowspan="5">QSIRecon</td>
  <td><code>qsirecon</code></td>
<td>2634</td>
<td>1374</td>
<td>684</td>
<td>156</td>
</tr>
<tr>
  <td><code>qsirecon-DIPYDKI</code></td>
<td>2634</td>
<td>1374</td>
<td>684</td>
<td>156</td>
</tr>
<tr>
  <td><code>qsirecon-DSIStudio</code></td>
<td>2634</td>
<td>1374</td>
<td>684</td>
<td>156</td>
</tr>
<tr>
  <td><code>qsirecon-TORTOISE_model-MAPMRI</code></td>
<td>2634</td>
<td>1374</td>
<td>684</td>
<td>156</td>
</tr>
<tr>
  <td><code>qsirecon-TORTOISE_model-tensor</code></td>
<td>2634</td>
<td>1374</td>
<td>684</td>
<td>156</td>
</tr>

<!-- Magnetic Resonance Spectroscopy -->
<tr>
  <td><strong>MRS</strong></td>
  <td>Osprey</td>
  <td><code>osprey</code></td>
<td>1527</td>
<td>736</td>
<td>381</td>
<td>102</td>
</tr>
</tbody>
</table>
