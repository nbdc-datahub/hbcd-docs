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

Diffusion MRI data are preprocessed through [QSIPrep](https://qsiprep.readthedocs.io/en/stable/) and these outputs passed to [QSIRecon](https://qsirecon.readthedocs.io/en/stable/) to run curated reconstruction workflows, each output to a unique QSIRecon derivative folder in the derivatives. Full details of HBCD diffusion MRI processing methods are described in [Cieslak et al. 2026](https://doi.org/10.1016/j.dcn.2026.101838).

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

### QSIPrep
Diffusion MRI data are preprocessed through [QSIPrep](https://qsiprep.readthedocs.io/en/stable/), which performs motion and distortion correction, MP-PCA denoising, co-registration to T1w images, spatial normalization (ANTs), and tissue segmentation ([Cieslak et al. 2021](https://doi.org/10.1038/s41592-021-01185-5), [Cieslak et al. 2026](https://doi.org/10.1016/j.dcn.2026.101838)). Preprocessed QSIPrep outputs are passed to [QSIRecon](https://qsirecon.readthedocs.io/en/stable/), which runs curated reconstruction workflows.

<div id="qsiprep-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji">
<i class="fa fa-folder-tree"></i>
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
</pre>
</div>

<!-- <span id="qsirecon-dsistudio"></span> -->
### QSIRecon-DSIStudio - *Diffusion Tensor Imaging (DTI)*
DSI Studio models diffusion with a 3D Gaussian distribution of water displacements. Key outputs include fractional anisotropy (FA), i.e. anisotropic diffusion (typically higher in white matter bundles with dense, parallel fibers) and mean diffusivity (MD), i.e. directionally averaged apparent diffusion coefficient (inversely related to cellular membrane density) (<a href="https://doi.org/10.1016/S0006-3495(94)80775-1">Basser 1994</a>).

<div id="dsistudio-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji"><i class="fa fa-folder-tree"></i></span>
<span class="text-with-link">
    <span class="text">QSIRecon-DSIStudio Derivatives</span>
    <a class="anchor-link" href="#dsistudio-derivs" title="Copy link"><i class="fa-solid fa-link"></i></a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<pre class="folder-tree">
qsirecon-DSIStudio/
└── sub-[ID]/
    └── ses-[V0X]/
        └── dwi/
            ├── *_space-ACPC_bundles-DSIStudio_<span class="var">{scalar|tdi}</span>stats.tsv
            ├── *_space-ACPC_model-gqi_bundle-<span class="var">{BUNDLE}</span>_streamlines.tck.gz
            ├── *_space-ACPC_model-gqi_bundlestats.csv
            ├── *_space-ACPC_model-gqi_dwimap.fib.gz
            ├── *_space-ACPC_model-gqi_dwimap.fib.gz.icbm152_adult.map.gz
            ├── *_space-ACPC_model-gqi_param-<span class="var">{gfa|iso|qa}</span>_dwimap.nii.gz
            ├── *_space-<span class="var">{SPACE}</span>_model-rdi_param-<span class="var">{rd1|rd2}</span>_dwimap.nii.gz
            └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-<span class="var">{PARAM}</span>_dwimap.nii.gz

<span class="hashtag"># ── LEGEND ─────────────────────────────</span>
<span class="var">BUNDLE</span>: <a href="../dmri.html">see full list</a>
<span class="var">PARAM</span>: See the <a href="#params-dsistudio">Model Parameters</a> table (DSI Studio, tensor)
<span class="var">SPACE</span>: ACPC, MNIInfant+1, MNIInfant+3, MNIInfant+5, MNIInfant+7
</pre>
</div>


<!-- <span id="qsirecon-dipydki"></span> -->
### QSIRecon-DIPYDKI - *Diffusion Kurtosis Imaging (DKI)*
DKI extends DTI to capture non-Gaussian diffusion. The main metric is mean kurtosis (MK), which is more sensitive to complex or restricted diffusion and often higher in dense white matter (<a href="https://doi.org/10.1002/mrm.20508">Jensen 2005</a>).

<div id="dki-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji"><i class="fa fa-folder-tree"></i></span>
<span class="text-with-link">
    <span class="text">QSIRecon-DIPYDKI Derivatives</span>
    <a class="anchor-link" href="#dki-derivs" title="Copy link"><i class="fa-solid fa-link"></i></a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<pre class="folder-tree">
qsirecon-DIPYDKI/
└── sub-[ID]/
    └── ses-[V0X]/
        └── dwi/
            ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
            ├── *_space-<span class="var">{SPACE}</span>_model-dki_param-<span class="var">{PARAM}</span>_dwimap.nii.gz
            └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-fa_dwimap.nii.gz

<span class="hashtag"># ── LEGEND ─────────────────────────────</span>
<span class="var">PARAM</span>: See the <a href="#params-dipydki">Model Parameters</a> table (DIPY, DKI)
<span class="var">SPACE</span>: ACPC, MNIInfant+1, MNIInfant+3, MNIInfant+5, MNIInfant+7
</pre>
</div>

<!-- <span id="qsirecon-tortoise"></span> -->
### QSIRecon-TORTOISE - *Mean Apparent Propagator MRI (MAP-MRI)*
MAP-MRI extends DTI by estimating the full spatial probability distribution (propagator) of water diffusion without assuming Gaussian distribution. This enables quantification of non-Gaussian diffusion and more accurate measures of directionality and anisotropy (<a href="https://doi.org/10.1016/j.neuroimage.2013.04.016">Özarslan 2013</a>). The file tree below includes derivatives from both <code>qsirecon-TORTOISE_model-MAPMRI</code> and <code>qsirecon-TORTOISE_model-tensor</code>.

**Key MAP-MRI metrics**
<table class="compact-table-no-vertical-lines">
<tbody>
<tr>
  </td>
  <td>
    <strong>Non-Gaussianity</strong><br>
    Quantifies the overall deviation from Gaussian diffusion.
  </td>
</tr>
<tr>
  <td>
    <strong>Parallel non-Gaussianity</strong><br>
    Quantifies deviation from Gaussian diffusion along the principal
    diffusion axis (fiber direction in white matter).
  </td>
</tr>
<tr>
  <td>
    <strong>Perpendicular non-Gaussianity</strong><br>
    Quantifies deviation from Gaussian diffusion perpendicular to
    the principal diffusion axis, often associated with restricted diffusion.
  </td>
</tr>
<tr>
  <td>
    <strong>Propagator anisotropy</strong><br>
    Quantifies anisotropy by measuring dissimilarity between the
    full MAP-MRI propagator and its fully isotropic counterpart. More accurate than FA.
  </td>
</tr>
<tr>
  <td>
    <strong>Return-to-axis probability</strong><br>
    Measures the probability density of a water molecule returning to
    the principal diffusion axis (primary eigenvector).
  </td>
</tr>
<tr>
  <td>
    <strong>Return-to-origin probability</strong><br>
    Measures the probability density of a water molecule returning to
    its starting point. Higher values generally indicate more restricted
    diffusion (e.g., small or impermeable cells). Inversely related to pore volume.
  </td>
</tr>
<tr>
  <td>
    <strong>Return-to-plane probability</strong><br>
    Measures the probability density of a water molecule returning to
    the plane perpendicular to the principal diffusion axis. Reflects
    diffusion along the axis of coherently oriented cylindrical structures.
  </td>
</tr>
</tbody>
</table>

<div id="map-mri-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji"><i class="fa fa-folder-tree"></i></span>
<span class="text-with-link">
    <span class="text">QSIRecon-TORTOISE Derivatives</span>
    <a class="anchor-link" href="#map-mri-derivs" title="Copy link"><i class="fa-solid fa-link"></i></a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<pre class="folder-tree">
qsirecon-TORTOISE_model-MAPMRI/
└── sub-[ID]/
    └── ses-[V0X]/
        └── dwi/
            ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
            ├── *_space-<span class="var">{SPACE}</span>_model-mapmri_param-<span class="var">{MAPMRI}</span>_dwimap.nii.gz
            └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-<span class="var">{TENSOR}</span>_dwimap.nii.gz

qsirecon-TORTOISE_model-tensor/
└── sub-[ID]/
    └── ses-[V0X]/
        └── dwi/
            ├── *_space-ACPC_bundles-DSIStudio_scalarstats.tsv
            └── *_space-<span class="var">{SPACE}</span>_model-tensor_param-<span class="var">{TENSOR}</span>_dwimap.nii.gz

<span class="hashtag"># ── LEGEND ─────────────────────────────</span>
<span class="var">MAPMRI</span>: See the <a href="#params-tortoise-mapmri">Model Parameters</a> table (TORTOISE, MAP-MRI)
<span class="var">TENSOR</span>: See the <a href="#params-tortoise-mapmri">MAPMRI folder</a> (inner shells) or <a href="#params-tortoise-tensor">tensor folder</a> (full shells) parameters (TORTOISE, Tensor)
<span class="var">SPACE</span>: ACPC, MNIInfant+1, MNIInfant+3, MNIInfant+5, MNIInfant+7
</pre>
</div>

### ModelArrayIO
Mass-univariate statistical modeling for large neuroimaging datasets, or [ModelArrayIO](https://modelarrayio.readthedocs.io/en/latest/), is a Python package that converts neuroimaging file formats to HDF5 (`.h5`) for compatibility with the [ModelArray R package](https://github.com/ModelArray/ModelArray). For HBCD diffusion data, ModelArrayIO is used as a downstream aggregation step, converting subject-level MRI scalar maps across QSIRecon reconstruction methods into cohort-level arrays. This enables efficient, large-scale statistical analyses via ModelArray without having to load individual subject files. See the [HBCD Processing Documentation 3.0](https://hbcd-cbrain-processing.readthedocs.io/release_3.0/modelarrayio.html#qsirecon-modelarrayio) for processing, paramater, and execution details.

<div id="modelarray-derivs" class="banner" onclick="toggleCollapse(this)">
<span class="emoji"><i class="fa fa-folder-tree"></i></span>
<span class="text-with-link">
    <span class="text">QSIRecon-ModelArrayIO Derivatives</span>
    <a class="anchor-link" href="#modelarray-derivs" title="Copy link"><i class="fa-solid fa-link"></i></a>
</span>
<span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<pre class="folder-tree">
qsirecon-ModelArrayIO/
    <span class="hashtag"># DIPYDKI outputs</span>
├── qsirecon-DIPYDKI_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|dki}</span>_param-<span class="var">{PARAM}</span>.<span class="var">{h5|csv}</span>
│
    <span class="hashtag"># DSI Studio outputs</span>
├── qsirecon-DSIStudio_space-<span class="var">{SPACE}</span>_model-<span class="var">{tensor|gqi|rdi}</span>_param-<span class="var">{PARAM}</span>.<span class="var">{h5|csv}</span>
│
    <span class="hashtag"># TORTOISE outputs</span>
├── qsirecon-TORTOISE_model-tensor_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.<span class="var">{h5|csv}</span>
└── qsirecon-TORTOISE_model-MAPMRI_space-<span class="var">{SPACE}</span>_param-<span class="var">{PARAM}</span>.<span class="var">{h5|csv}</span>

<span class="hashtag"># ── LEGEND ─────────────────────────────</span>
<span class="var">PARAM</span>: See the <a href="#model-parameters">Model Parameters</a> table
<span class="var">SPACE</span>: MNIInfant+1, MNIInfant+3, MNIInfant+5, MNIInfant+7 <i>(ACPC is not aggregated)</i>
</pre>
</div>

## Model Parameters 
Scalar parameters (<code>{PARAM}</code> in the file trees above) for every reconstruction method.

<table class="compact-table-no-vertical-lines grouped-param-table" width="100%">
<thead>
<tr>
  <th>Model</th>
  <th>Parameter</th>
  <th>Description</th>
  <th>Shells</th>
  <th>Category</th>
</tr>
</thead>
<tbody>

<!-- qsirecon-DIPYDKI -->
<tr class="param-group" id="params-dipydki" style="border-top: 2px solid #aaa; background-color: #f2f4f7;">
  <th colspan="5" style="text-align: left;"><span class="arrow">▸</span> qsirecon-DIPYDKI <a class="anchor-link" href="#params-dipydki" title="Copy link" onclick="event.stopPropagation()"><i class="fa-solid fa-link"></i></a></th>
</tr>
<tr>
  <td rowspan="9" style="vertical-align: top;"><strong>DKI</strong></td>
  <td><code>ad</code></td>
  <td>Axial diffusivity</td>
  <td rowspan="9" style="vertical-align: top; white-space: nowrap;">◎ Full</td>
  <td>Complex Diffusivity</td>
</tr>
<tr>
  <td><code>ak</code></td>
  <td>Axial kurtosis</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>fa</code></td>
  <td>Fractional anisotropy</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>kfa</code></td>
  <td>Kurtosis fractional anisotropy</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>md</code></td>
  <td>Mean diffusivity</td>
  <td>Complex Diffusivity</td>
</tr>
<tr>
  <td><code>mk</code></td>
  <td>Mean kurtosis</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>mkt</code></td>
  <td>Mean kurtosis tensor</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>rd</code></td>
  <td>Radial diffusivity</td>
  <td>Complex Diffusivity</td>
</tr>
<tr>
  <td><code>rk</code></td>
  <td>Radial kurtosis</td>
  <td>Diffusion Kurtosis</td>
</tr>

<!-- qsirecon-DSIStudio -->
<tr class="param-group" id="params-dsistudio" style="border-top: 2px solid #aaa; background-color: #f2f4f7;">
  <th colspan="5" style="text-align: left;"><span class="arrow">▸</span> qsirecon-DSIStudio <a class="anchor-link" href="#params-dsistudio" title="Copy link" onclick="event.stopPropagation()"><i class="fa-solid fa-link"></i></a></th>
</tr>

<!-- GQI -->
<tr>
  <td rowspan="3" style="vertical-align: top;"><strong>GQI</strong></td>
  <td><code>gfa</code></td>
  <td>Generalized fractional anisotropy</td>
  <td rowspan="3" style="vertical-align: top; white-space: nowrap;">◎ Full</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>iso</code></td>
  <td>Isotropic diffusion</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>qa</code></td>
  <td>Quantitative anisotropy</td>
  <td>Diffusion Anisotropy</td>
</tr>

<!-- Tensor -->
<tr style="border-top: 1.5px solid #ccc;">
  <td rowspan="13" style="vertical-align: top;"><strong>Tensor</strong></td>
  <td><code>ad</code></td>
  <td>Axial diffusivity (first eigenvalue) from a tensor fit</td>
  <td rowspan="13" style="vertical-align: top; white-space: nowrap;">◉ Inner</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>fa</code></td>
  <td>Fractional anisotropy from a tensor fit</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>ha</code></td>
  <td>Helix angle from tensor fit</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>md</code></td>
  <td>Mean diffusivity from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>rd</code></td>
  <td>Radial diffusivity from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>rd1</code></td>
  <td>Lambda 2 (second eigenvalue) from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>rd2</code></td>
  <td>Lambda 3 (third eigenvalue) from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>txx</code></td>
  <td>Tensor fit txx</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>txy</code></td>
  <td>Tensor fit txy</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>txz</code></td>
  <td>Tensor fit txz</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>tyy</code></td>
  <td>Tensor fit tyy</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>tyz</code></td>
  <td>Tensor fit tyz</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>tzz</code></td>
  <td>Tensor fit tzz</td>
  <td>&mdash;</td>
</tr>

<!-- qsirecon-TORTOISE_model-MAPMRI -->
<tr class="param-group" id="params-tortoise-mapmri" style="border-top: 2px solid #aaa; background-color: #f2f4f7;">
  <th colspan="5" style="text-align: left;"><span class="arrow">▸</span> qsirecon-TORTOISE_model-MAPMRI <a class="anchor-link" href="#params-tortoise-mapmri" title="Copy link" onclick="event.stopPropagation()"><i class="fa-solid fa-link"></i></a></th>
</tr>

<!-- MAP-MRI -->
<tr>
  <td rowspan="8" style="vertical-align: top; white-space: nowrap;"><strong>MAP-MRI</strong></td>
  <td><code>ng</code></td>
  <td>Non-Gaussianity</td>
  <td rowspan="8" style="vertical-align: top; white-space: nowrap;">◎ Full</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>ngpar</code></td>
  <td>Non-Gaussianity parallel</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>ngperp</code></td>
  <td>Non-Gaussianity perpendicular</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>pa</code></td>
  <td>Propagator anisotropy</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>path</code></td>
  <td>Thresholded propagator anisotropy</td>
  <td>Diffusion Kurtosis</td>
</tr>
<tr>
  <td><code>rtap</code></td>
  <td>Return to axis probability</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>rtop</code></td>
  <td>Return to origin probability</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>rtpp</code></td>
  <td>Return to plane probability</td>
  <td>Mean Diffusivity</td>
</tr>

<!-- Tensor -->
<tr style="border-top: 1.5px solid #ccc;">
  <td rowspan="5" style="vertical-align: top;"><strong>Tensor</strong></td>
  <td><code>ad</code></td>
  <td>Axial diffusivity</td>
  <td rowspan="5" style="vertical-align: top; white-space: nowrap;">◉ Inner</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>am</code></td>
  <td>A0 from a tensor fit</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>fa</code></td>
  <td>Fractional anisotropy from a tensor fit</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>li</code></td>
  <td>Lattice index</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>rd</code></td>
  <td>Radial diffusivity from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>

<!-- qsirecon-TORTOISE_model-tensor -->
<tr class="param-group" id="params-tortoise-tensor" style="border-top: 2px solid #aaa; background-color: #f2f4f7;">
  <th colspan="5" style="text-align: left;"><span class="arrow">▸</span> qsirecon-TORTOISE_model-tensor <a class="anchor-link" href="#params-tortoise-tensor" title="Copy link" onclick="event.stopPropagation()"><i class="fa-solid fa-link"></i></a></th>
</tr>
<tr>
  <td rowspan="5" style="vertical-align: top;"><strong>Tensor</strong></td>
  <td><code>ad</code></td>
  <td>Axial diffusivity</td>
  <td rowspan="5" style="vertical-align: top; white-space: nowrap;">◎ Full</td>
  <td>Mean Diffusivity</td>
</tr>
<tr>
  <td><code>am</code></td>
  <td>A0 from a tensor fit</td>
  <td>&mdash;</td>
</tr>
<tr>
  <td><code>fa</code></td>
  <td>Fractional anisotropy from a tensor fit</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>li</code></td>
  <td>Lattice index</td>
  <td>Diffusion Anisotropy</td>
</tr>
<tr>
  <td><code>rd</code></td>
  <td>Radial diffusivity from a tensor fit</td>
  <td>Mean Diffusivity</td>
</tr>

</tbody>
</table>

---

## Quality Control Summary Statistics

Automated QC for processed diffusion data is fairly robust, with metrics provided in sub-[ID]_ses-[V0X]_space-ACPC_desc-image_qc.tsv within the QSIPrep derivatives (see [QSIPrep documentation](https://qsiprep.readthedocs.io/en/stable/outputs.html#quality-control-data) for details). Below are distributions of automated QC metrics from HBCD visits V02 and V03. Higher Neighboring DWI Correlation (NDC; closer to 1) and Contrast-to-Noise Ratio (CNR) indicate better image quality. NDC can also be used as a covariate in analyses to account for QC variation.

***Source: [Cieslak et al. 2026](https://doi.org/10.1016/j.dcn.2026.101838)***      
**Left**: NDC calculated pre- and post-processing for each vendor using combined AP/PA scans    
**Right**: Shell-wise CNR calculated by Eddy. We do not provide exclusion threshold recommendations because all data passed preliminary QC. However, NDC and CNR are useful covariates when analyzing other derivatives.

<img src="../images/ndc_cnr_comparison.svg" width="95%" height="auto" class="center">

---

{{ references(instruments.dmri) }}

