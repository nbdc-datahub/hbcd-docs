# Diffusion MRI (dMRI)

{{ alert_warning(instruments.dmri) }}
{{ data_warning(instruments.dmri) }}
{{ issues_banner() }}

---

**Diffusion-Weighted Imaging (DWI)** measures the diffusion of water molecules in tissue and is used to model white matter microstructure and structural connectivity in the central nervous system. 

## Protocol

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See <a href="https://hbcdsequences.readthedocs.io/en/latest/">HBCD Study MRI Protocols</a> for full protocol, sequence installation, and operation instructions.</span> </div>

In brief, the DWI protocol acquires roughly 140 diffusion-weighted echo planar images at four b-values (diffusion-weighting) between 0 and 3000 s/mm2 (12-13 minutes total acquisition time). For raw image acquisition, a minimum of 60% of the diffusion-weighted volumes are required to be collected for the acquisition to be deemed successful.

<table class="table-no-vertical-lines">
<thead>
<tr>
<th>Scanner model</th>
<th>Philips Achieva</th>
<th>Philips MR7700</th>
<th>Philips R2D2</th>
<th>Siemens Prisma</th>
<th>Siemens Prisma Fit</th>
<th>GE MR750</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Gmax (mT/m)</strong></td>
<td>54.3</td>
<td>59.7</td>
<td>59.8</td>
<td>73.7</td>
<td>73.7</td>
<td>49.6</td>
</tr>
<tr>
<td><strong>&delta; (ms)</strong></td>
<td>19.81</td>
<td>17.47</td>
<td>17.5</td>
<td>14.2</td>
<td>14.2</td>
<td>21.8</td>
</tr>
<tr>
<td><strong>&Delta; (ms)</strong></td>
<td>42.82</td>
<td>44.36</td>
<td>44.45</td>
<td>42.97</td>
<td>42.97</td>
<td>43.1</td>
</tr>
</tbody>
</table>

## Processing & Derivatives

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See the {{ hbcd_processing_site }} for full pipeline configuration and processing details.</span> </div>

Diffusion MRI data are preprocessed through [QSIPrep](https://qsiprep.readthedocs.io/en/stable/), which performs motion and distortion correction, MP-PCA denoising, co-registration to T1w images, spatial normalization (ANTs), and tissue segmentation ([Cieslak et al. 2021](https://doi.org/10.1038/s41592-021-01185-5), [Cieslak et al. 2026](https://doi.org/10.1016/j.dcn.2026.101838)). Preprocessed QSIPrep outputs are passed to [QSIRecon](https://qsirecon.readthedocs.io/en/stable/), which runs curated reconstruction workflows, including ODF/FOD reconstruction, tractography, Fixel estimation, and regional connectivity. The diffusion encoding provided via the multiple QSIRecon derivative folders enable the estimation of multiple diffusion MRI models to create the derived data, outlined below. Full details of HBCD diffusion MRI processing and methods are described in [Cieslak et al. 2026](https://doi.org/10.1016/j.dcn.2026.101838).

<table class="table-no-vertical-lines"> 
<thead> <th>Pipeline</th> <th>Folder</th> <th>Description</th> </thead> 
<tbody> 
<tr> <td><b>QSIPrep</b></td> <td><code>qsiprep/</code></td> <td>Preprocessed diffusion data, transforms, QC metrics & reports</td> </tr> 
<tr> <td><b>QSIRecon</b></td> <td><code>qsirecon/</code></td> <td><a href="https://qsirecon.readthedocs.io/">QSIRecon</a> workflow logs and configuration files</td> </tr> 
<tr> <td><b>QSIRecon-DSIStudio</b></td> <td><code>qsirecon-DSIStudio/</code></td> <td><a href="https://dsi-studio.labsolver.org/">DSI Studio</a> DTI reconstruction & tractography</td> </tr>
<tr> <td><b>QSIRecon-DIPYDKI</b></td> <td><code>qsirecon-DIPYDKI/</code></td> <td><a href="https://dipy.org/">DIPY</a> Diffusion kurtosis (DKI) and tensor-derived maps</td> </tr> 
<tr> 
<td rowspan="2"><b>QSIRecon-TORTOISE</b></td>
<td><code>qsirecon-TORTOISE_model-MAPMRI/</code></td>
<td><a href="https://github.com/QMICodeBase/TORTOISEV4">TORTOISE</a> MAP-MRI and scalar maps</td> </tr> 
<tr>
<td><code>qsirecon-TORTOISE_model-tensor/</code></td>
<td><a href="https://github.com/QMICodeBase/TORTOISEV4">TORTOISE</a> Tensor fits and scalar maps</td> </tr> 
</tbody> </table> 

#### QSIPrep

<div id="qsiprep-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-diagram-project"></i>
</span>
<span class="text-with-link">
    <span class="text">QSIPrep Derivatives</span>
    <a class="anchor-link" href="#qsiprep-derivs" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content"> 
<pre class="folder-tree">hbcd/
└── derivatives/
    └── qsiprep/
        └── sub-[ID]/
            ├── log/
            └── ses-[V0X]/
                ├── anat/
                │   <span class="hashtag"># Transforms</span>
                │   ├── *_from-<span class="var">{ACPC_to-anat|anat_to-ACPC}</span>_mode-image_xfm.mat
                │   ├── *_from-<span class="var">{ACPC_to-MNIInfant+1|MNIInfant+1_to-ACPC}</span>_mode-image_xfm.h5
                │   ├── *_from-orig_to-anat_mode-image_xfm.txt
                │
                │   <span class="hashtag"># Structural outputs (ACPC space)</span>
                │   ├── *_space-ACPC_desc-preproc_T2w.nii.gz <span class="hashtag">(+JSON)</span>
                │   ├── *_space-ACPC_desc-<span class="var">{aseg_dseg|brain_mask}</span>.nii.gz
                │   └── *_space-ACPC_dseg.nii.gz
                │
                ├── dwi/
                │   <span class="hashtag"># QC & confounds</span>
                │   ├── *_desc-confounds_timeseries.tsv
                │   ├── *_desc-<span class="var">{image|pepolar}</span>_qc.tsv
                │   ├── *_space-ACPC_desc-slice_qc.json
                │
                │   <span class="hashtag"># Preprocessed data</span>
                │   ├── *_space-ACPC_desc-preproc_dwi.nii.gz <span class="hashtag">(+JSON)</span>
                │   ├── *_space-ACPC_desc-preproc_dwi.<span class="var">{bval|bvec|b|b_table.txt}</span>
                │   ├── *_space-ACPC_dwiref.nii.gz
                │
                │   <span class="hashtag"># Masks & maps</span>
                │   ├── *_space-ACPC_desc-brain_mask.nii.gz
                │   └── *_space-ACPC_model-eddy_stat-cnr_dwimap.nii.gz <span class="hashtag">(+JSON)</span>
                │
                ├── figures/
                └── sub-[ID]_ses-[V0X].html
<a href="../../../help/resources/#how-to-read-file-trees"><i style="color: #199bd6; margin-right: 4px;" class="fa fa-circle-info"></i> How To Read File Trees →</a>
</pre>
</div>
<p></p>


#### QSIRecon

The table below summarizes the QSIRecon parametric microstructure maps generated for HBCD. Click to expand the infoboxes below for more information and to view the derivative outputs for each of the model outputs.

##### Model Parameters
<table class="compact-table-no-vertical-lines">
<thead>
<tr>
<th>QSIRecon Workflow</th>
<th>Model (Shells)</th>
<th>Parameters</th>
<th>Description</th>
</tr>
</thead>
<tbody>
<!-- DSI Studio -->
<tr>
<td rowspan="3"><b>DSI Studio</b></td>
<td rowspan="3"><b>gqi</b> (Full shells)</td>
<td>gfa</td><td>Generalized fractional anisotropy</td>
</tr>
<tr><td>iso</td><td>Isotropic diffusion component</td></tr>
<tr><td>qa</td><td>Quantitative anisotropy</td></tr>
<tr>
<td rowspan="5"><b>DSI Studio</b></td>
<td rowspan="5"><b>tensor</b> (Inner shells)</td>
<td>fa</td><td>Fractional anisotropy</td>
</tr>
<tr><td>ad / md / rd</td><td>Axial / Mean / Radial diffusivity</td></tr>
<tr><td>rd1 / rd2</td><td>Second and third eigenvalues (λ₂ / λ₃)</td></tr>
<tr><td>ha</td><td>Helix angle</td></tr>
<tr><td>txx / txy / txz / tyy / tyz / tzz</td><td>Diffusion tensor elements</td></tr>
<!-- DIPY DKI -->
<tr>
<td rowspan="4"><b>DIPY DKI</b></td>
<td rowspan="4"><b>dki</b> (Full shells)</td>
<td>ad / ak</td><td>Axial diffusivity / Axial kurtosis</td>
</tr>
<tr><td>fa / kfa</td><td>Fractional anisotropy / Kurtosis FA</td></tr>
<tr><td>md / mk / mkt</td><td>Mean diffusivity / Mean kurtosis / Mean kurtosis tensor</td></tr>
<tr><td>rd / rk</td><td>Radial diffusivity / Radial kurtosis</td></tr>
<!-- TORTOISE MAPMRI -->
<tr>
<td rowspan="4"><b>TORTOISE-MAPMRI</b></td>
<td rowspan="4"><b>mapmri</b> (Full shells)</td>
<td>ng / ngpar / ngperp</td><td>Non-Gaussianity / Parallel NG / Perpendicular NG</td>
</tr>
<tr><td>fa / kfa</td><td>Fractional anisotropy / Kurtosis FA</td></tr>
<tr><td>pa / path</td><td>Propagator anisotropy / Thresholded PA</td></tr>
<tr><td>rtap / rtop / rtpp</td><td>Return-to-axis / origin / plane probability</td></tr>
<tr>
<td rowspan="3"><b>TORTOISE-MAPMRI</b></td>
<td rowspan="3"><b>tensor</b> (Inner shells)</td>
<td>ad / rd</td><td>Axial / Radial diffusivity</td>
</tr>
<tr><td>am / fa</td><td>A0 (mean signal) / Fractional anisotropy</td></tr>
<tr><td>li</td><td>Lattice index</td></tr>
<!-- TORTOISE Tensor -->
<tr>
<td rowspan="5"><b>TORTOISE-Tensor</b></td>
<td rowspan="5"><b>tensor</b> (Full shells)</td>
<td>ad / rd</td><td>Axial / Radial diffusivity</td>
</tr>
<tr><td>am / fa</td><td>A0 (mean signal) / Fractional anisotropy</td></tr>
<tr><td>li</td><td>Lattice index</td></tr>
</tbody>
</table>

---

<!-- DSI STUDIO DERIVS -->
<div id="dti-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-diagram-project"></i>
</span>
<span class="text-with-link">
    <span class="text">Diffusion Tensor Imaging (DTI) - DSI Studio Model</span>
    <a class="anchor-link" href="#dti-derivs" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content">      
DSI Studio models diffusion with a 3D Gaussian distribution of water displacements. Key outputs include fractional anisotropy (FA), i.e. anisotropic diffusion (typically higher in white matter bundles with dense, parallel fibers) and mean diffusivity (MD), i.e. directionally averaged apparent diffusion coefficient (inversely related to cellular membrane density) (<a href="https://doi.org/10.1016/S0006-3495(94)80775-1">Basser 1994</a>).
<pre class="folder-tree">
hbcd/
└── derivatives/
    ├── qsirecon-DSIStudio/
    │   └── sub-[ID]/
    │       └── ses-[V0X]/
    │           ├── dwi/
    │           │   ├── *_space-ACPC_bundles-DSIStudio_<span class="var">{scalar|tdi}</span>stats.tsv
    │           │   ├── *_space-ACPC_model-gqi_bundle-<span class="var">{BUNDLE}</span>_streamlines.tck.gz
    │           │   ├── *_space-ACPC_model-gqi_bundlestats.csv
    │           │   ├── *_space-ACPC_model-gqi_dwimap.fib.gz
    │           │   ├── *_space-ACPC_model-gqi_dwimap.fib.gz.icbm152_adult.map.gz
    │           │   ├── *_space-ACPC_model-gqi_param-<span class="var">{gfa|iso|qa}</span>_dwimap.nii.gz
    │           │   ├── *_space-<span class="var">{SPACE}</span>_model-rdi_param-<span class="var">{rd1|rd2}</span>_dwimap.nii.gz
    │           │   └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-<span class="var">{PARAM}</span>_dwimap.nii.gz
    │           ├── figures/*
    │           └── sub-[ID]_ses-[V0X].html

<span class="hashtag"># ── Parameter Legend ───────────────────────────────────────</span>
<span class="var">BUNDLE</span>: <a href="../dmri.html">see full list</a>
<span class="var">PARAM</span>: See DSI Studio → tensor values in <a href="#model-parameters">Model Parameters</a> table <i>(fa → t*)</i>

<span class="hashtag"># ── Session-dependent values ─────────────────────────────</span>
<span class="var">SPACE</span>: ACPC, MNIInfant+1 (ses-V02), MNIInfant+3 (ses-V03), MNIInfant+5 (ses-V04), MNIInfant+7 (ses-V05)
</pre>
</div>


<div id="dki-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-diagram-project"></i>
</span>
<span class="text-with-link">
    <span class="text">Diffusion Kurtosis Imaging (DKI) - DIPY DKI</span>
    <a class="anchor-link" href="#dki-derivs" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content">   
DKI extends DTI to capture non-Gaussian diffusion. The main metric is mean kurtosis (MK), which is more sensitive to complex or restricted diffusion and often higher in dense white matter (<a href="https://doi.org/10.1002/mrm.20508">Jensen 2005</a>).

<pre class="folder-tree">
    ├── qsirecon-DIPYDKI/
    │   └── sub-[ID]/
    │       └── ses-[V0X]/
    │           ├── dwi/
    │           │   # DIPY DKI
    │           │   ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
    │           │   ├── *_space-<span class="var">{SPACE}</span>_model-dki_param-<span class="var">{PARAM}</span>_dwimap.nii.gz
    │           │   └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-fa_dwimap.nii.gz
    │           ├── figures/*
    │           └── sub-[ID]_ses-[V0X].html

<span class="hashtag"># ── Parameter Legend ───────────────────────────────────────</span>
<span class="var">PARAM</span>: See DIPY DKI values in <a href="#model-parameters">Model Parameters</a> table <i>(ad → rk)</i>

<span class="hashtag"># ── Session-dependent values ─────────────────────────────</span>
<span class="var">SPACE</span>: ACPC, MNIInfant+1 (ses-V02), MNIInfant+3 (ses-V03), MNIInfant+5 (ses-V04), MNIInfant+7 (ses-V05)
</pre>
</div>

<div id="map-mri-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa-solid fa-diagram-project"></i>
</span>
<span class="text-with-link">
    <span class="text">Mean Apparent Propagator MRI (MAP-MRI) - TORTOISE</span>
    <a class="anchor-link" href="#map-mri-derivs" title="Copy link">
        <i class="fa-solid fa-link"></i>
    </a>
</span>
<span class="arrow rotate">▸</span>
</div>
<div class="collapsible-content">  
The file tree below displays derivatives for both TORTOISE derivative folders, <code>qsirecon-TORTOISE_model-MAPMRI/</code> and <code>qsirecon-TORTOISE_model-tensor/</code>. MAP-MRI Extends DTI by estimating the full spatial probability distribution (propagator) of water diffusion without assuming Gaussian distribution. This enables quantification of non-Gaussian diffusion and more accurate measures of directionality and anisotropy (<a href="https://doi.org/10.1016/j.neuroimage.2013.04.016">Özarslan 2013</a>). The 
<pre class="folder-tree">
    ├── qsirecon-TORTOISE_model-MAPMRI/
    │   └── sub-[ID]/
    │       └── ses-[V0X]/
    │           ├── dwi/
    │           │   ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
    │           │   ├── *_space-<span class="var">{SPACE}</span>_model-mapmri_param-<span class="var">{MAPMRI}</span>_dwimap.nii.gz
    │           │   └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-<span class="var">{TENSOR}</span>_dwimap.nii.gz
    │           ├── figures/*
    │           └── sub-[ID]_ses-[V0X].html
    │
    └── qsirecon-TORTOISE_model-tensor/
        └── sub-[ID]/
            └── ses-[V0X]/
                └── dwi/
                    ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
                    └── *_space-{SPACE}_model-tensor_param-<span class="var">{TENSOR}</span>_dwimap.nii.g


<span class="hashtag"># ── Parameter Legend ───────────────────────────────────────</span>
<span class="var">MAPMRI</span>: See TORTOISE-MAPMRI values in <a href="#model-parameters">Model Parameters</a> table <i>(ng → rtpp)</i>
<span class="var">TENSOR</span>: See TORTOISE-Tensor values in <a href="#model-parameters">Model Parameters</a> table <i>(ad → li)</i>

<span class="hashtag"># ── Session-dependent values ─────────────────────────────</span>
<span class="var">SPACE</span>: ACPC, MNIInfant+1 (ses-V02), MNIInfant+3 (ses-V03), MNIInfant+5 (ses-V04), MNIInfant+7 (ses-V05)
</pre>

<table class="compact-table-no-vertical-lines">
<thead>  <tr>    <th>Metric</th>    <th>Description</th>  </tr></thead>
<tbody>
<tr><td>Propagator Anisotropy (PA)</td>
  <td>Quantifies anisotropy by computing the dissimilarity of the full MAP-MRI propagator from its fully isotropic counterpart. More accurate than FA.</td>
</tr>
<tr><td>Non-Gaussianity (NG)</td>
  <td>Quantifies deviation from Gaussian diffusion. <strong>NG</strong> measures overall deviation, <strong>NGpar</strong> along the primary diffusion axis (fiber direction in white matter), and <strong>NGperp</strong> perpendicular to it (often related to restriction).</td>
</tr>
<tr><td>Return To Origin Probability (RTOP)</td>
  <td>Probability that a water molecule returns to its starting point. Low in unrestricted diffusion (large cells), high in restricted diffusion (small or impermeable cells). Inversely related to pore volume.</td>
</tr>
<tr><td>Return To Axis Probability (RTAP)</td>
 <td>Probability that a water molecule returns to the principal diffusion axis (primary eigenvector).</td>
</tr>
<tr><td>Return To Plane Probability (RTPP)</td>
<td>Reciprocal of mean cylinder length and inversely proportional to axial diffusivity; Related to diffusion taking place within coherently oriented cylinders.</td>
</tr>
</tbody>
</table>
</div>


## ModelArrayIO
Mass-univariate statistical modeling for large neuroimaging datasets, or [ModelArrayIO](https://modelarrayio.readthedocs.io/en/latest/), is a Python package that converts neuroimaging file formats to HDF5 (`.h5`) for compatibility with the [ModelArray R package](https://github.com/ModelArray/ModelArray). For HBCD diffusion data, ModelArrayIO is used as a downstream aggregation step, converting subject-level MRI scalar maps across QSIRecon reconstruction methods into cohort-level arrays. This enables efficient, large-scale statistical analyses via ModelArray without having to load individual subject files. See the [HBCD Processing Documentation 3.0](https://hbcd-cbrain-processing.readthedocs.io/release_3.0/modelarrayio.html#qsirecon-modelarrayio) for processing, paramater, and execution details.

The QSIRecon-ModelArrayIO outputs include scalar maps from all four reconstruction methods.
<!-- 
- DIPYDKI
- DSI Studio
- TORTOISE model-tensor
- TORTOISE MAPMRI -->


<!-- <div id="modelarray" class="banner" onclick="toggleCollapse(this)" style="background-color: #f0dcfb;">
  <span class="emoji"><i class="fa fa-folder-tree"></i></span>
  <span class="text-with-link">
    <span class="text">ModelArrayIO Derivatives</span>
    <a class="anchor-link" href="#modelarray" title="Copy link">
      <i class="fa-solid fa-link"></i>
    </a>
  </span>
  <span class="arrow">▸</span>
</div>
<div class="collapsible-content"> -->
<pre style="font-size: 11px;" class="folder-tree">
hbcd/
└── derivatives/
    └── qsirecon-ModelArrayIO/
        │    <span class="comment"># DIPYDKI outputs</span>
        ├── qsirecon-DIPYDKI_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|dki}</span>_param-<span class="var">{PARAM}</span>.h5
        ├── qsirecon-DIPYDKI_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|dki}</span>_param-<span class="var">{PARAM}</span>.csv
        │
        │    <span class="comment"># DSI Studio outputs</span>
        ├── qsirecon-DSIStudio_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|gqi|rdi}</span>_param-<span class="var">{PARAM}</span>.h5
        ├── qsirecon-DSIStudio_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|gqi|rdi}</span>_param-<span class="var">{PARAM}</span>.csv
        │
        │    <span class="comment"># TORTOISE model-tensor outputs</span>
        ├── qsirecon-TORTOISE_model-tensor_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.h5
        ├── qsirecon-TORTOISE_model-tensor_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.csv
        │
        │    <span class="comment"># TORTOISE MAPMRI outputs</span>
        ├── qsirecon-TORTOISE_model-MAPMRI_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.h5
        └── qsirecon-TORTOISE_model-MAPMRI_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.csv

<span class="hashtag"># ── Label Legend ─────────────────────────────────────────────</span>
<span class="var">PARAM</span>    : QSIRecon scalar map/parameter
<span class="var">SPACE</span>    : MNIInfant+1, MNIInfant+3, MNIInfant+5, MNIInfant+7
</pre>

<div class="param-filter">
<label for="param-method">Select reconstruction method to view associated <code>&lt;PARAM&gt;</code> values:</label>
<select id="param-method">
<option value="" selected disabled>Select</option>
<option value="DIPYDKI">DIPY</option>
<option value="DSIStudio">DSIStudio</option>
<option value="TORTOISE_model-tensor">TORTOISE (tensor)</option>
<option value="TORTOISE_model-MAPMRI">TORTOISE (MAPMRI)</option>
</select>
</div>

<div class="table-wrap">
<table class="param-table">
<thead>
<tr>
  <th>Reconstruction Method</th>
  <th>Param</th>
  <th>Description</th>
  <th>Underlying Model</th>
</tr>
</thead>
<tbody>
<tr class="param-empty">
  <td colspan="4">Select a reconstruction method above.</td>
</tr>
<!-- DIPY -->
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">fa</span></td>
  <td class="desc-text">Fractional Anisotropy</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">ad</span></td>
  <td class="desc-text">Axial Diffusivity</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">rd</span></td>
  <td class="desc-text">Radial Diffusivity</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">md</span></td>
  <td class="desc-text">Mean Diffusivity</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">ak</span></td>
  <td class="desc-text">Axial Kurtosis</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">mk</span></td>
  <td class="desc-text">Mean Kurtosis</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">mkt</span></td>
  <td class="desc-text">Mean Kurtosis Tensor</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">rk</span></td>
  <td class="desc-text">Radial Kurtosis</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<tr data-subtype="DIPY" hidden>
  <td><span class="badge badge-dipy">DIPY</span></td>
  <td><span class="param-code">kfa</span></td>
  <td class="desc-text">Kurtosis Fractional Anisotropy</td>
  <td><span class="model-badge">DKI</span></td>
</tr>
<!-- DSIStudio -->
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">fa</span></td>
  <td class="desc-text">Fractional Anisotropy</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">ad</span></td>
  <td class="desc-text">Axial Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">rd</span></td>
  <td class="desc-text">Radial Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">md</span></td>
  <td class="desc-text">Mean Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">ha</span></td>
  <td class="desc-text">Helix Angle</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">gfa</span></td>
  <td class="desc-text">Generalized Fractional Anisotropy</td>
  <td><span class="model-badge">GQI</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">qa</span></td>
  <td class="desc-text">Quantitative Anisotropy</td>
  <td><span class="model-badge">GQI</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">iso</span></td>
  <td class="desc-text">Isotropic Diffusion</td>
  <td><span class="model-badge">GQI</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">rd1</span></td>
  <td class="desc-text">Restricted Diffusion Index 1</td>
  <td><span class="model-badge">RDI</span></td>
</tr>
<tr data-subtype="DSIStudio" hidden>
  <td><span class="badge badge-dsistudio">DSIStudio</span></td>
  <td><span class="param-code">rd2</span></td>
  <td class="desc-text">Restricted Diffusion Index 2</td>
  <td><span class="model-badge">RDI</span></td>
</tr>
<!-- TORTOISE Tensor -->
<tr data-subtype="TORTOISE_model-tensor" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">fa</span></td>
  <td class="desc-text">Fractional Anisotropy</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="TORTOISE_model-tensor" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">ad</span></td>
  <td class="desc-text">Axial Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="TORTOISE_model-tensor" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">rd</span></td>
  <td class="desc-text">Radial Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="TORTOISE_model-tensor" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">am</span></td>
  <td class="desc-text">Axial Mean Diffusivity</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<tr data-subtype="TORTOISE_model-tensor" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">li</span></td>
  <td class="desc-text">Linearity Index</td>
  <td><span class="model-badge">Tensor</span></td>
</tr>
<!-- TORTOISE MAPMRI -->
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">ng</span></td>
  <td class="desc-text">Non-Gaussianity</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">ngpar</span></td>
  <td class="desc-text">Non-Gaussianity (parallel)</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">ngperp</span></td>
  <td class="desc-text">Non-Gaussianity (perpendicular)</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">pa</span></td>
  <td class="desc-text">Propagator Anisotropy</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">path</span></td>
  <td class="desc-text">Propagator Anisotropy (thresholded)</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">rtap</span></td>
  <td class="desc-text">Return-to-Axis Probability</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">rtop</span></td>
  <td class="desc-text">Return-to-Origin Probability</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
<tr data-subtype="TORTOISE_model-MAPMRI" hidden>
  <td><span class="badge badge-tortoise">TORTOISE</span></td>
  <td><span class="param-code">rtpp</span></td>
  <td class="desc-text">Return-to-Plane Probability</td>
  <td><span class="model-badge">MAPMRI</span></td>
</tr>
</tbody>
</table>
</div>

<!-- </div> -->

---

## Quality Control Summary Statistics

{{ qc(instruments.dmri) }}

<img src="../images/ndc_cnr_comparison.svg" width="95%" height="auto" class="center">

---

{{ references(instruments.dmri) }}



<style>
.param-filter {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-bottom: 4px;
}

.param-filter label {
  font-size: 0.85rem;
  color: #475569;
  margin: 0;
}

.param-filter select {
  font-size: 0.85rem;
  padding: 4px 8px;
  border: 1px solid #e2e8f0;
  border-radius: 6px;
  color: #334155;
  background: #fff;
  cursor: pointer;
}

.param-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.9rem;
}

.param-table thead tr {
  border-bottom: 2px solid #e2e8f0;
}

.param-table th {
  text-align: left;
  padding: 10px 14px;
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #64748b;
}

.param-table td {
  padding: 9px 14px;
  border-bottom: 1px solid #f1f5f9;
  vertical-align: middle;
}

.param-table tbody tr:hover td {
  background: #f8fafc;
}

.param-table tr[hidden] {
  display: none;
}

.param-table .badge {
  display: inline-block;
  padding: 2px 10px;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.03em;
}

.badge-dipy {
  background: #EEEDFE;
  color: #3C3489;
}

.badge-dsistudio {
  background: #E1F5EE;
  color: #085041;
}

.badge-tortoise {
  background: #FAEEDA;
  color: #633806;
}

.model-badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 5px;
  font-size: 0.75rem;
  color: #475569;
  background: #f1f5f9;
}

.param-code {
  font-family: ui-monospace, monospace;
  font-size: 0.82rem;
  background: #f1f5f9;
  color: #334155;
  padding: 2px 7px;
  border-radius: 4px;
}

.desc-text {
  color: #475569;
}

.table-wrap {
  border: 1px solid #e2e8f0;
  border-radius: 10px;
  overflow: hidden;
  margin-top: 12px;
}

.param-empty td {
  color: #94a3b8;
  font-style: italic;
}
</style>

<script>
document.addEventListener("DOMContentLoaded", function () {
  const select = document.getElementById("param-method");
  if (!select) return;

  const rows = document.querySelectorAll(
    ".param-table tbody tr[data-subtype]"
  );
  const empty = document.querySelector(".param-table .param-empty");
  const emptyCell = empty.querySelector("td");

  select.addEventListener("change", function () {
    let shown = 0;

    rows.forEach(function (row) {
      const match = row.dataset.subtype === select.value;
      row.hidden = !match;

      if (match) shown++;
    });

    empty.hidden = shown > 0;

    if (shown === 0) {
      emptyCell.textContent =
        "No parameters listed for " + select.value + ".";
    }
  });
});
</script>



<!-- Automated QC for processed diffusion data is fairly robust, with metrics provided in <code>sub-[ID]_ses-[V0X]_space-ACPC_desc-image_qc.tsv</code> within the QSIPrep derivatives (see <a href="https://qsiprep.readthedocs.io/en/latest/preprocessing.html#quality-control-data">QSIPrep documentation</a> for details). Below are distributions of automated QC metrics from HBCD visits V02 and V03. Higher Neighboring DWI Correlation (NDC; closer to 1) and Contrast-to-Noise Ratio (CNR) indicate better image quality. NDC can also be used as a covariate in analyses to account for QC variation. 
<p><strong>Left</strong>: NDC calculated pre- and post-processing for each vendor using combined AP/PA scans<br>  
<strong>Right</strong>: Shell-wise CNR calculated by Eddy. We do not provide exclusion threshold recommendations because all data passed preliminary QC. However, NDC and CNR are useful covariates when analyzing other derivatives.</p> -->
