# Magnetic Resonance Spectroscopy (MRS)

{{ alert_warning(instruments.mrs) }}
{{ data_warning(instruments.mrs) }}
{{ issues_banner() }}

---

**Magnetic Resonance Spectroscopy (MRS)** measures biochemicals involved in neuronal metabolism, neurotransmission, and oxidative stress, enabling investigation of mechanisms underlying structural, functional, and behavioral development. HBCD is the first study of this scale to incorporate MRS into a comprehensive pediatric neuroimaging protocol.

## Protocol
<div class="banner">
<span class="emoji"><i class="fa-regular fa-lightbulb"></i></span>
<span class="text">See <a href="https://hbcdsequences.readthedocs.io">HBCD Study MRI Protocols</a> for full protocols and sequence installation, and operation instructions.</span>
</div>

MRS data are acquired via Integrated Short-TE and Hadamard Multi-Sequence (ISTHMUS) ([Hui et al., 2024](https://doi.org/10.1016/j.jneumeth.2024.110206); [Oeltzschner et al., 2019](https://doi.org/10.1016/j.neuroimage.2018.10.002)). Primary metabolites measured for HBCD include: 

- **N-acetylaspartate (NAA)**: marker of neuronal mitochondrial metabolism
- **Glutamate** and **γ-aminobutyric acid (GABA)**: principal excitatory and inhibitory neurotransmitters
- **Glutathione (GSH)**: major antioxidant protecting against reactive oxygen species
- Additional metabolites include lactate, ascorbate, creatine, myo-inositol, glutamine, and total choline 


A key challenge in MRS is sensitivity to scanner frequency drift, which can degrade data quality by altering editing efficiency and signal contributions (<a href="https://doi.org/10.1002/mrm.25009">Harris et al., 2014</a>). To address this, HBCD incorporates interleaved water referencing for real-time frequency correction, initially implemented on Philips systems and later extended to Siemens and GE platforms (<a href="https://doi.org/10.1002/jmri.25304">Edden et al., 2016</a>).


## Processing & Derivatives

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See the {{ hbcd_processing_site }} for full pipeline configuration and processing details.</span> </div>

HBCD MRS data are processed using [OSPREY-BIDS](https://osprey-bids.readthedocs.io/en/latest/index.html), a customized processing pipeline based on OSPREY ([Oeltzschner et al., 2020](https://doi.org/10.1016/j.jneumeth.2020.108827); [Zöllner et al., 2023](https://doi.org/10.1007/s10916-023-01969-6)). The primary outputs are estimates of metabolite concentrations, provided across multiple quantification methods and spectra. Selection of the appropriate derivative depends on both the quantification method and the metabolite of interest.

<div id="derivatives" class="banner" onclick="toggleCollapse(this)">
  <span class="emoji"><i class="fa fa-folder-tree"></i></span>
  <span class="text-with-link">
<span class="text">OSPREY-BIDS Derivatives</span>
  <a class="anchor-link" href="#derivatives" title="Copy link">
  <i class="fa-solid fa-link"></i>
  </a>
  </span>
  <span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<pre class="folder-tree" style="font-size: 0.8em;">
hbcd/
└── derivatives/
    └── osprey/
        └── sub-[ID]/
            └── ses-[V0X]/
                ├── HERCULES/
                │   ├── PreOspreyLocalizerReg/
                │   │   ├── <span class="var">{aal|c1|c2|c3}</span>reference_seg_aligned_to_localizer.nii.gz
                │   │   ├── reference_<span class="var">{img|seg}</span>_aligned_to_localizer.nii.gz
                │   │   ├── readme.txt
                │   │   ├── registration_summary.json
                │   │   └── transform_mat.npy
                │   │
                │   ├── QuantifyResults/
                │   │   ├── <span class="var">{diff1|diff2|sum}</span>_AlphaCorrWaterScaledGroupNormed_Voxel_1_Basis_1.tsv
                │   │   ├── <span class="var">{diff1|diff2|sum}</span>_<span class="var">{AlphaCorr|CSF|raw|TissCorr}</span>WaterScaled_Voxel_1_Basis_1.tsv
                │   │   └── <span class="var">{diff1|diff2|sum}</span>_<span class="var">{amplMets|tCr}</span>_Voxel_1_Basis_1.tsv
                │   │
                │   ├── SegMaps/
                │   │   ├── sub-[ID]_ses-[V0X]_acq-hercules_svs.nii_space-scanner_Voxel-1_label-<span class="var">{ROI}</span>.nii.gz
                │   │   └── TissueFractions_Voxel_1.tsv
                │   │
                │   ├── VoxelMasks/
                │   │   └── sub-[ID]_ses-[V0X]_acq-hercules_svs_space-scanner_mask.nii.gz
                │   │
                │   ├── LogFile.txt
                │   ├── QM_processed_spectra.tsv
                │   ├── subject_names_and_excluded.tsv 
                │   ├── SummaryMRSinMRS.md
                │   └── wrapper_settings.mat
                │
                └── unedited/
                <span class="hashtag"># Mirrors HERCULES/ structure - only unique filenames are displayed below</span>
                    ├── QuantifyResults/
                    │   ├── A_AlphaCorrWaterScaledGroupNormed_Voxel_1_Basis_1.tsv
                    │   ├── A_<span class="var">{AlphaCorr|CSF|raw|TissCorr}</span>WaterScaled_Voxel_1_Basis_1.tsv
                    │   └── A_<span class="var">{amplMets|tCr}</span>_Voxel_1_Basis_1.tsv
                    ├── SegMaps/
                    │   └── sub-[ID]_ses-[V0X]_acq-shortTE_svs.nii_space-scanner_Voxel-1_label-<span class="var">{ROI}</span>.nii.gz
                    └── VoxelMasks/
                        └── sub-[ID]_ses-[V0X]_acq-shortTE_svs_space-scanner_mask.nii.gz

<span class="hashtag"># Label Values Legend</span>
<span class="var">ROI</span>: CSF, GM, Tha, WM
</pre>
</div>

### Quantification Methods
Metabolite concentrations are estimated relative to internal reference signals. Because the optimal reference for HBCD data has not yet been established, multiple quantification methods are provided (see [Harris et al., 2015](https://doi.org/10.1002/jmri.24903)). We recommend **tissue-corrected water-scaled concentrations** as the default for most analyses.

<table class="compact-table-no-vertical-lines" width="100%">
<thead>
<tr>
  <th>Quantification Method</th>
  <th>Recommended Use</th>
</tr>
</thead>
<tbody>
<tr>
  <td><strong>Tissue-corrected water-scaled</strong></td>
  <td><i class="fa-solid fa-star" style="color: #e9b824;"></i> <strong>Recommended default</strong> for most analyses (<code>tisscorrwaterscaled</code> tables)</td>
</tr>
<tr>
  <td>Alpha-corrected variants</td>
  <td>Use only for GABA+ quantification</td>
</tr>
<tr>
  <td>Metabolite-to-creatine ratios</td>
  <td>Use only for tissue-based analyses. Values are normalized to total creatine (tCr), which is absent from CSF</td>
</tr>
<tr>
  <td>Unscaled model amplitudes</td>
  <td>Do not use for analysis</td>
</tr>
</tbody>
</table>

### Spectrum Selection by Metabolite

The ISTHMUS acquisition generates four spectra, each modeled independently using linear combination modeling with an inclusive basis set to account for potential contributions from multiple metabolites. Each spectrum is optimal for quantifying a different subset of metabolites. The following table identifies the recommended spectrum for each metabolite and the corresponding data table for **tissue-corrected water-scaled concentrations** recommended for analysis above.
 
<table class="table-no-vertical-lines">
<thead><tr><th>Spectrum</th><th>Best-Quantified Metabolites</th><th>Table Name</th></tr></thead>
<tbody>
<tr><td>Short-TE Unedited</td><td>tNAA, tCr, tCho, mI, Glx, Scyllo</td><td><code>img_osprey_unedited_a_tisscorrwaterscaled_voxel_1_basis_1</code></td>
</tr>
<tr><td>HERCULES Sum</td><td>NAA, Glu, Gln</td><td><code>img_osprey_hercules_sum_tisscorrwaterscaled_voxel_1_basis_1</code></td>
</tr>
<tr><td>HERCULES Diff1</td><td>GABA+</td><td><code>img_osprey_hercules_diff1_tisscorrwaterscaled_voxel_1_basis_1</code></td>
</tr>
<tr><td>HERCULES Diff2</td><td>GSH, Lac, NAAG, PE</td><td><code>img_osprey_hercules_diff2_tisscorrwaterscaled_voxel_1_basis_1</code></td>
</tr>
</tbody>
</table>

---

<div id="ref" class="banner" onclick="toggleCollapse(this)">
  <span class="emoji"><i class="fa-solid fa-book-open"></i></span>
  <span class="text-with-link">
  <span class="text">References</span>
  <a class="anchor-link" href="#ref" title="Copy link">
  <i class="fa-solid fa-link"></i>
  </a>
  </span>
  <span class="arrow">▸</span>
</div>
<div class="collapsible-content">
<div class="references">
    <p>Bottomley, P. A. (1987). Spatial localization in NMR spectroscopy in vivo. <em>Annals of the New York Academy of Sciences</em>, 508(1), 333–348. <a href="https://doi.org/10.1111/j.1749-6632.1987.tb32915.x">https://doi.org/10.1111/j.1749-6632.1987.tb32915.x</a></p>
    <p>Edden, R. A. E., Oeltzschner, G., Harris, A. D., Puts, N. A. J., Chan, K. L., Boer, V. O., Schär, M., & Barker, P. B. (2016). Prospective frequency correction for macromolecule-suppressed GABA editing at 3T. <em>Journal of Magnetic Resonance Imaging</em>, 44(6), 1474–1482.. <a href="https://doi.org/10.1002/jmri.25304">https://doi.org/10.1002/jmri.25304</a></p>
    <p>Harris, A. D., Glaubitz, B., Near, J., John Evans, C., Puts, N. A. J., Schmidt-Wilcke, T., Tegenthoff, M., Barker, P. B., & Edden, R. A. E. (2014). Impact of frequency drift on gamma-aminobutyric acid-edited MR spectroscopy. <em>Magnetic Resonance in Medicine</em>, 72(4), 941–948. <a href="https://doi.org/10.1002/mrm.25009">https://doi.org/10.1002/mrm.25009</a></p>
     <p>Harris, A. D., Puts, N. A. J., & Edden, R. A. E. (2015). Tissue correction for GABA-edited MRS: Considerations of voxel composition, tissue segmentation, and tissue relaxations.<em>Journal of Magnetic Resonance Imaging</em>, 42(5), 1431–1440. <a href="https://doi.org/10.1002/jmri.24903">https://doi.org/10.1002/jmri.24903</a></p>
    <p>Hui, S. C. N., Murali-Manohar, S., Zöllner, H. J., Hupfeld, K. E., Davies-Jenkins, C. W., Gudmundson, A. T., Song, Y., Yedavalli, V., Wisnowski, J. L., Gagoski, B., Oeltzschner, G., & Edden, R. A. E. (2024). Integrated Short-TE and Hadamard-edited Multi-Sequence (ISTHMUS) for advanced MRS. <em>Journal of Neuroscience Methods</em>, 409(110206), 110206. <a href="https://doi.org/10.1016/j.jneumeth.2024.110206">https://doi.org/10.1016/j.jneumeth.2024.110206</a></p>
    <p>Oeltzschner, G., Saleh, M. G., Rimbault, D., Mikkelsen, M., Chan, K. L., Puts, N. A. J., & Edden, R. A. E. (2019). Advanced Hadamard-encoded editing of seven low-concentration brain metabolites: Principles of HERCULES. <em>NeuroImage</em>, 185, 181–190. <a href="https://doi.org/10.1016/j.neuroimage.2018.10.002">https://doi.org/10.1016/j.neuroimage.2018.10.002</a></p>
    <p>Oeltzschner, G., Zöllner, H. J., Hui, S. C. N., Mikkelsen, M., Saleh, M. G., Tapper, S., & Edden, R. A. E. (2020). Osprey: Open-source processing, reconstruction & estimation of magnetic resonance spectroscopy data. Journal of Neuroscience Methods, 343(108827), 108827. <a href="https://doi.org/10.1016/j.jneumeth.2020.108827">https://doi.org/10.1016/j.jneumeth.2020.108827</a></p>
    <p>Träber, F., Block, W., Lamerichs, R., Gieseke, J., & Schild, H. H. (2004). 1H metabolite relaxation times at 3.0 tesla: Measurements of T1 and T2 values in normal brain and determination of regional differences in transverse relaxation. <em>Journal of Magnetic Resonance Imaging</em>, 19(5), 537–545. <a href="https://doi.org/10.1002/jmri.20053">https://doi.org/10.1002/jmri.20053</a></p>
    <p>Zöllner, H. J., Davies-Jenkins, C. W., Lee, E. G., Hendrickson, T. J., Clarke, W. T., Edden, R. A. E., Wisnowski, J. L., Gudmundson, A. T., & Oeltzschner, G. (2023). Continuous automated analysis workflow for MRS studies. Journal of Medical Systems, 47(1), 69. <a href="https://doi.org/10.1007/s10916-023-01969-6">https://doi.org/10.1007/s10916-023-01969-6</a></p>
</div>
</div>


 
<!-- generated by ISTHMUS acquisition. Each spectra is modeled separately using linear combination modeling with an inclusive basis set and is 
optimal for quantifying a particular subset of metabolites -->
<!-- Alternative quantification method outputs in the release data include:

- **Alpha-corrected variants**: Use only for GABA+
- **Metabolite-to-tCR (total creatine) ratios**:	Use for tissue-based analysis only (tCR not present in CSF)
- **Unscaled model amplitudes**: Do not use for analysis -->
