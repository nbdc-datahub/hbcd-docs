# Quantitative MRI (qMRI)

{{ alert_warning(instruments.qmri) }}
{{ data_warning(instruments.qmri) }}
{{ issues_banner() }}

---

**Quantitative MRI (qMRI)** provides more reliable markers of brain tissue microstructure by directly measuring tissue relaxation properties ([Deoni 2010](https://doi.org/10.1097/RMR.0b013e31821e56d8); [Does 2018](https://doi.org/10.1016/j.neuroimage.2017.12.087)). Conventional T1-weighted (T1w) and T2-weighted (T2w) images, by comparison, reflect relative differences in tissue properties, with image contrast strongly influenced by acquisition parameters, participant positioning, and scanner hardware. These dependencies limit biological interpretability and complicate comparisons across participants, sessions, and sites. Such limitations are particularly pronounced in pediatric imaging, where rapid developmental changes in free water distribution, iron content, and myelination further alter image contrast. qMRI

## Protocol

<div class="banner">
<span class="emoji"><i class="fa-regular fa-lightbulb"></i></span>
<span class="text">See <a href="https://hbcdsequences.readthedocs.io">HBCD Study MRI Protocols</a> for full protocols and sequence installation, and operation instructions.</span>
</div>

The HBCD Study acquires 3D-QALAS, a time-efficient 3D sequence that combines interleaved Look-Locker acquisition with a T2-preparation pulse ([Kvernby et al. 2014](https://doi.org/10.1186/s12968-014-0102-0)). This approach enables simultaneous estimation of T1/T2 relaxation times and proton density (PD) maps from a single scan and has been validated across major MRI vendors ([Fujita et al. 2019](https://doi.org/10.1016/j.mri.2019.08.031)).

**QALAS**       
QALAS is a multi-contrast MRI sequence that produces five brain volumes using turbo-flash readouts with varying T1 and T2 weightings (acquisition time ~5 min for Siemens and ~4 min for GE/Philips). These volumes are combined to estimate T1, T2, and proton density (PD) maps. The sequence starts with a T2-preparation pulse, which adds T2 weighting to the first volume. An inversion pulse follows, imparting T1 weighting to the next four volumes. See the 3D-QALAS sequence in [Fujita et. al, 2024](https://onlinelibrary.wiley.com/doi/10.1002/mrm.29939).

**B1+ Fieldmaps**       
The HBCD protocol includes a short B1+ field map acquisition (~30–45 seconds across all scanner types) to calibrate flip angle measurements, which can vary spatially due to B1+ field inhomogeneity. This calibration is required for accurate T1, T2, and PD estimation. Because the transmit B1+ field varies smoothly across space, coarse spatial resolution is sufficient, enabling rapid acquisition. Vendor-specific implementations in the HBCD protocol include Actual Flip Angle Imaging (AFI) for GE and Philips, and a pre-saturation turbo-FLASH readout for Siemens ([Yarnykh 2007](https://doi.org/10.1002/mrm.21120)).

## Processing & Derivatives
<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See the {{ hbcd_processing_site }} for full pipeline configuration and processing details.</span> </div>

{{ suppx(instruments.qmri, "1") }}

<pre class="folder-tree">
<span class="hashtag"># JSON files excluded for brevity</span>
hbcd/
└── derivatives/
    <span class="hashtag"># SyMRI</span>
    ├── symri/ 
    │   └── sub-[ID]/
    │       └── ses-[V0X]/
    │           └── anat/
    │               ├── sub-[ID]_ses-[V0X]_acq-QALAS_{T1w|T2w}.nii.gz
    │               ├── sub-[ID]_ses-[V0X]_acq-QALAS_T2map.nii.gz
    │               └── sub-[ID]_ses-[V0X]_acq-QALAS_desc-SymriContainer.log
    │
    <span class="hashtag"># qMRI PostProc</span>
    └── qmri_postproc/
        └── sub-[ID]/
            └── ses-[V0X]/
                └── anat/
                    ├── sub-[ID]_ses-[V0X]_desc-AsegROIs_scalarstats.tsv
                    ├── sub-[ID]_ses-[V0X]_desc-BilateralAsegROIs_scalarstats.tsv
                    ├── sub-[ID]_ses-[V0X]_desc-RegistrationQCAid.png   
                    ├── sub-[ID]_ses-[V0X]_space-T2w_desc-QALAS_T2map.nii.gz
                    └── sub-[ID]_ses-[V0X]_space-QALAS_desc-aseg_dseg.nii.gz
</pre>

---

{{ references(instruments.qmri) }}
