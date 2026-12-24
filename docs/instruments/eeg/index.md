# EEG Protocols & Release Data

## EEG Protocols
EEG protocols are described in detail in [Fox et al. 2024](https://doi.org/10.1016/j.dcn.2024.101447) and fully documented the [HBCD EEG Acquisition Protocol](https://zenodo.org/records/14795030) and the [HBCD E-Prime Task Manual](https://docs.google.com/document/d/1PghQQpLbxjQavtVlHyIz7JVJxlyKcC4Do8z8j7srdaI/). The HBCD study includes four EEG tasks collected during visits V03, V04, V06, and V08:

- [**MMN** - Auditory Mismatch Negativity](tasks/mmn.md)
- [**FACE** - Faces](tasks/faces.md)
- [**VEP** - Visual Evoked Potential](tasks/vep.md)
- [**RS** - Video Resting State](tasks/rs.md)

<img src="images/EEG-Parameters-V03.png" alt="V03 EEG Protocol">
<img src="images/EEG-parameters-V04_V06.png" alt="V04/V06 EEG Protocol">

## Release Data
{{ alert_warning(instruments.eeg) }}
{{ data_warning(instruments.eeg) }}
{{ issues_banner() }}
<br>

EEG release data include the following:

- **[Raw BIDS](#raw-eeg-bids)**: Raw imaging/spectroscopy data in the standardized BIDS format under `eeg/`
- **[HBCD-MADE pipeline derivatives](#hbcd-made-derivatives)**: Processed, analysis-ready pipeline outputs
- **[Tabular EEG](../index.md#eeg)**: Questionnaires/forms and tabulated HBCD-MADE derivatives

## Raw EEG BIDS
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
<p>BIDS conversion was performed with the <a href="https://github.com/aces/eeg2bids">EEG2BIDS Wizard</a>, a custom MATLAB application for HBCD EEG data management and formatting, installed at all HBCD sites. After each EEG session, raw data are uploaded to the Wizard, which converts them to the BIDS standard.</p>
</div>
<p></p>

Each participant’s BIDS `eeg/` folder contains task-specific .set and .fdt EEG recordings, along with channel metadata (*channels* and *events* TSV files). Electrodes are placed on either the head or chest (*acq-eeg/ecg*) and electrode placement information is stored in *electrodes* TSV files accompanied by *coordsystem* JSON files that define the Cartesian coordinates. Finally, the `sourcedata/` subfolder includes impedance measurements (*impedances* JSON) used to ensure good electrode contact and task *eventlogs* txt files describing stimulus presentation timing.

<pre class="folder-tree">
<span><a href="../../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>
hbcd/
└── rawdata/
    └── sub-[ID]/
        └── ses-[V0X]/
            └── eeg/
              <span class="hashtag"># Task Acquisitions</span>
                ├── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-<span class="var">{eeg|ecg}</span>_run-[X]_channels.tsv
                ├── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-<span class="var">{eeg|ecg}</span>_run-[X]_eeg.set <span class="hashtag">(+JSON)</span>
                ├── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-<span class="var">{eeg|ecg}</span>_run-[X]_events.tsv <span class="hashtag">(+JSON)</span>
                ├── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-eeg_run-[X]_eeg.fdt
              <span class="hashtag"># Electrode Placement</span>
                ├── *_acq-eeg_space-<span class="var">{CapTrak|CTF}</span>_electrodes.tsv
                ├── *_acq-eeg_space-<span class="var">{CapTrak|CTF}</span>_coordsystem.json
                └── sourcedata/
                    ├── *_acq-eeg_flags.json
                    ├── *_acq-eeg_impedances.json
                    └── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-eeg_run-[X]_eventlogs.txt
</pre>

## HBCD-MADE Derivatives

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See the {{ hbcd_processing_site }} for full pipeline configuration and processing details.</span> </div>

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See <a href="../../changelog/release-notes/#derivative-availability-by-visit">Release Notes</a> for participant counts by visit.</span></div>

{{ suppx(instruments.eeg, "1") }}

<pre class="folder-tree">
<span><a href="../../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>
hbcd/
└── derivatives/
    └── made/
        └── sub-[ID]/
            └── ses-[V0X]/
                └── eeg/
                    ├── filtered_data/
                    │   └── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-eeg_run-[X]_desc-filtered_eeg<span class="var">{.fdt|.set}</span>
                    │
                    ├── ica_data/
                    │   ├── *_adjustReport.txt
                    │   └── *_desc-mergedICA_eeg<span class="var">{.fdt|.set}</span>
                    │
                    ├── merged_data/
                    │   └── *_desc-merged_eeg<span class="var">{.fdt|.set}</span>
                    │   └── *_desc-merged_eeg.json
                    │
                    ├── processed_data/
                    │   ├── *.jpg <span class="comment"># Topographic and ERP plots- <a href="https://docs-hbcd-made.readthedocs.io/en/latest/expected-outputs/#expected-outputs-from-hbcd-made">see details</a></span>
                    │   ├── *_task-RS_<span class="var">{Log|db|Abs}</span>PowerSpectra.csv
                    │   ├── *_task-RS_spectra.mat
                    │   ├── *_task-<span class="var">{FACE|MMN|VEP}</span>_ERPSummaryStats.csv
                    │   ├── *_task-<span class="var">{FACE|MMN|VEP}</span>_ERPTrialMeasures.csv
                    │   ├── *_task-<span class="var">{FACE|MMN|VEP}</span>_acq-eeg_run-[X]_ERP.mat
                    │   └── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-eeg_run-[X]_desc-filteredprocessed_eeg<span class="var">{.fdt|.set}</span>
                    │
                    ├── *_acq-eeg_preprocessingReport.csv
                    └── *_task-<span class="var">{FACE|MMN|RS|VEP}</span>_acq-eeg_run-[X]_MADEspecification.json
</pre>


<!-- ##### File Selection For Processing -->

{{ suppx(instruments.eeg, "2") }}

## HBCD ECG Derivatives

<div class="banner" style="margin-bottom: 1em;"> <span class="emoji"><i class="fa-solid fa-circle-info"></i><i class="fa fa-person-cane"></i></span> <span class="text">See the {{ hbcd_processing_site }} for full pipeline configuration and processing details.</span> </div>

ECG data were processed via the [HBCD ECG](https://github.com/DCAN-Labs/HBCD_ECG_pipeline) pipeline, a BIDS-style ECG quality-control and analysis workflow for task-based EEG/ECG recordings.

<pre class="folder-tree">
<span><a href="../../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>
hbcd/
└── derivatives/
    └── hbcd_ecg/
        └── sub-[ID]/
            └── ses-[V0X]/
                └── ecg/
                    └── rs-task/
                        ├── csv/
                        │   ├── *_task-RS_final_rpeaks_rr.csv
                        │   └── *_task-RS_summary.csv
                        │
                        ├── data/
                        │   ├── *_task-RS_filtered_ecg.set
                        │   ├── *_task-RS_final_processed_ecg.set
                        │   └── *_task-RS_raw_bas_trsp.set
                        │
                        └── png/*
</pre>


---

{{ references(instruments.eeg) }}
