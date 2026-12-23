
<style>
.compact-table-no-vertical-lines th {
  white-space: nowrap !important;
}
.compact-table-no-vertical-lines td:nth-child(1) {
  white-space: nowrap !important;
}
.compact-table-no-vertical-lines td:nth-child(2) {
  white-space: nowrap !important;
}
.compact-table-no-vertical-lines td:nth-child(4) {
  text-align: center;
  white-space: nowrap;
}
.compact-table-no-vertical-lines td:nth-child(4) a + a {
  margin-left: 0.5rem;
}
</style>

# HBCD Processing Pipelines

The HBCD processing pipelines are a collection of modular tools used to process HBCD Study data, including magnetic resonance imaging/spectroscopy (MRI/MRS), electroencephalography (EEG), and biosensor data. Pipeline outputs are provided within the data release as file-based derivatives. The table below includes links to the <a href="https://www.nmind.org/proceedings/">NMIND Evaluated Tools</a> page for each pipeline.

**Full technical details on how each pipeline was executed and configured is available in {{ hbcd_processing_site }},** with pipeline-specific parameters detailed under **Tool Names** (e.g., 'File Selection For Processing' and 'Quality Control Selection Information').

<div class="admin-note" markdown="1">
LUCI NOTE: update table to reorganize links to HBCD DOcs pages and also include pipeline versions. also add new HBCD-ECG pipeline

update links across site:

- Pipelines - was: standards/pipelines.md    - now standards/processing/index.md    
- Processing & Derivative Standards:  - was standards/pipelines.md     - now standards/processing/standards.md   
</div>


<div id="pipelines" class="banner" onclick="toggleCollapse(this)">
  <span class="emoji">
    <i class="fa-solid fa-diagram-project"></i>
  </span>
  <span class="text-with-link">
    <span class="text">HBCD Processing Pipelines & Relevant Links to Documentation</span>
    <a class="anchor-link" href="#pipelines" title="Copy link">
      <i class="fa-solid fa-link"></i>
    </a>
  </span>
  <span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content open">

<!-- TABLE LEGEND -->
<div class="table-legend">
  <span class="legend-item">
    <i class="fa-solid fa-book legend-icon"></i>
    Pipeline developer documentation
  </span>
  <span class="legend-item">
    <i class="fa-solid fa-shield legend-icon"></i>
    NMIND evaluation
  </span>
</div>

<table class="compact-table-no-vertical-lines">
<thead>
<tr>
  <th>Pipeline</th>
  <th>HBCD Derivatives</th>
  <th>Pipeline Description</th>
  <th>External Links</th>
</tr>
</thead>
<tbody>

<tr class="table-group-row">
  <td colspan="4">Structural &amp; Functional MRI</td>
</tr>

<tr>
  <td><a href="../../instruments/mri/smri/#qc-pipelines-mriqc-bme-x">MRIQC</a></td>
  <td><code>mriqc/</code></td>
  <td>Extracts image quality metrics from raw MRI data</td>
  <td>
    <a href="https://mriqc.readthedocs.io/en/latest/" aria-label="View MRIQC developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/mriqc/" aria-label="View MRIQC NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/smri/#qc-pipelines-mriqc-bme-x">BME-X</a></td>
  <td><code>bme_x/</code></td>
  <td>Enhances structural T1w/T2w image quality</td>
  <td>
    <a href="https://brain-mri-enhancement.readthedocs.io/" aria-label="View BME-X developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/bmex/" aria-label="View BME-X NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/smri/#bibsnet">BIBSNet</a></td>
  <td><code>bibsnet/</code></td>
  <td>Automated tissue segmentation for infant MRI via deep learning model</td>
  <td>
    <a href="https://bibsnet.readthedocs.io/en/latest/" aria-label="View BIBSNet developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/bibsnet/" aria-label="View BIBSNet NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/fmri/#infant-fmriprep">Infant-fMRIPrep</a></td>
  <td><code>nibabies-{HASH}/</code></td>
  <td>Preprocesses structural and functional MRI data</td>
  <td>
    <a href="https://nibabies.readthedocs.io/en/latest/" aria-label="View Infant-fMRIPrep developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/nibabies/" aria-label="View Infant-fMRIPrep NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/smri/#m-crib-s-freesurfer">FreeSurfer</a></td>
  <td><code>freesurfer-{HASH}/</code></td>
  <td>Reconstructs cortical surfaces (workflow run in Infant fMRIPrep)</td>
  <td>
    <a href="https://doi.org/10.1016/j.neuroimage.2020.116946" aria-label="View FreeSurfer publication" title="View pipeline publication"><i class="fa-solid fa-book"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/smri/#m-crib-s-freesurfer">M-CRIB-S</a></td>
  <td><code>mcribs-{HASH}/</code></td>
  <td>Reconstructs neonatal cortical surfaces (workflow run in Infant fMRIPrep)</td>
  <td>
    <a href="https://doi.org/10.1038/s41598-020-61326-2" aria-label="View M-CRIB-S publication" title="View pipeline publication"><i class="fa-solid fa-book"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/fmri/#xcp-d">XCP-D</a></td>
  <td><code>xcp_d-{HASH}/</code></td>
  <td>Functional MRI post-processing (denoising, connectivity matrices, etc.)</td>
  <td>
    <a href="https://xcp-d.readthedocs.io/en/latest/" aria-label="View XCP-D developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/xcpd/" aria-label="View XCP-D NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/fmri/#modelarrayio">ModelArrayIO</a></td>
  <td><code>xcp_d-*-ModelArrayIO/</code></td>
  <td>Aggregates cohort-level HDF5 arrays from XCP-D</td>
  <td>
    <a href="https://pennlinc.github.io/ModelArray/" aria-label="View ModelArrayIO developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/" aria-label="Browse NMIND proceedings for ModelArrayIO (fMRI)" title="Browse NMIND proceedings"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

<tr class="table-group-row">
  <td colspan="4">Quantitative MRI</td>
</tr>
<tr>
  <td><a href="../../instruments/mri/qmri/#processing-derivatives">SyMRI</a></td>
  <td><code>symri/</code></td>
  <td>Generates synthetic MRI contrasts and quantitative tissue maps</td>
  <td>
    <a href="https://syntheticmr.com/products/symri-neuro/" aria-label="View SyMRI product information" title="View pipeline product information"><i class="fa-solid fa-book"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/qmri/#processing-derivatives">qMRI Postproc</a></td>
  <td><code>qmri_postproc/</code></td>
  <td>Performs minimal post-processing of SyMRI images</td>
  <td>
    <a href="https://hbcd-symri-postproc.readthedocs.io/en/latest/" aria-label="View qMRI Postproc developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/hbcd_qmri_postproc/" aria-label="View qMRI Postproc NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

<tr class="table-group-row">
  <td colspan="4">Diffusion MRI</td>
</tr>
<tr>
  <td><a href="../../instruments/mri/dmri/#qsiprep">QSIPrep</a></td>
  <td><code>qsiprep/</code></td>
  <td>Preprocesses dMRI data (e.g. motion and distortion correction)</td>
  <td>
    <a href="https://qsiprep.readthedocs.io/en/latest/" aria-label="View QSIPrep developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/qsiprep/" aria-label="View QSIPrep NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/dmri/#qsirecon">QSIRecon</a></td>
  <td><code>qsirecon-*/</code></td>
  <td>Runs post-processing reconstruction workflows</td>
  <td>
    <a href="https://qsirecon.readthedocs.io/en/latest/" aria-label="View QSIRecon developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/qsirecon/" aria-label="View QSIRecon NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>
<tr>
  <td><a href="../../instruments/mri/dmri/#modelarrayio">ModelArrayIO</a></td>
  <td><code>qsirecon-ModelArrayIO/</code></td>
  <td>Aggregates cohort-level HDF5 arrays</td>
  <td>
    <a href="https://pennlinc.github.io/ModelArray/" aria-label="View ModelArrayIO developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/" aria-label="Browse NMIND proceedings for ModelArrayIO (dMRI)" title="Browse NMIND proceedings"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

<tr class="table-group-row">
  <td colspan="4">Magnetic Resonance Spectroscopy</td>
</tr>
<tr>
  <td><a href="../../instruments/mri/mrs/#mrs-processing-derivatives">OSPREY-BIDS</a></td>
  <td><code>osprey/</code></td>
  <td>Processes MRS data using OSPREY-compatible BIDS inputs and outputs</td>
  <td>
    <a href="https://osprey-bids.readthedocs.io/en/latest/" aria-label="View OSPREY-BIDS developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/osprey_bids/" aria-label="View OSPREY-BIDS NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

<tr class="table-group-row">
  <td colspan="4">EEG</td>
</tr>

<tr>
  <td><a href="../../instruments/eeg/#hbcd-ecg-derivatives">HBCD ECG</a></td>
  <td><code>hbcd_ecg/</code></td>
  <td>Task-based EEG/ECG recording quality control and analysis pipeline.</td>
  <td>
    <a href="https://github.com/DCAN-Labs/HBCD_ECG_pipeline" aria-label="View HBCD-MADE developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
  </td>
</tr>

<tr>
  <td><a href="../../instruments/eeg/#hbcd-made-derivatives">HBCD-MADE</a></td>
  <td><code>made/</code></td>
  <td>Processes EEG data using MADE-compatible BIDS inputs and outputs</td>
  <td>
    <a href="https://docs-hbcd-made.readthedocs.io/en/latest/" aria-label="View HBCD-MADE developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/hbcdmade/" aria-label="View HBCD-MADE NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

<tr class="table-group-row">
  <td colspan="4">Wearable Sensors</td>
</tr>
<tr>
  <td><a href="../../instruments/sensors/wearsensors/#derivatives">HBCD-Motion</a></td>
  <td><code>motion/</code></td>
  <td>Processes leg movement data from wearable sensor recordings</td>
  <td>
    <a href="https://hbcd-motion-postproc.readthedocs.io/en/latest/" aria-label="View HBCD-Motion developer documentation" title="View developer documentation"><i class="fa-solid fa-book"></i></a>
    <a href="https://www.nmind.org/proceedings/hbcd_motion_postproc/" aria-label="View HBCD-Motion NMIND evaluation" title="View NMIND evaluation"><i class="fa-solid fa-shield"></i></a>
  </td>
</tr>

</tbody>
</table>

</div>