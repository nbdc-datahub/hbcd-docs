# Infant Heart Rate

{{ readme_summary(instruments.gabi) }}
{{ alert_warning(instruments.gabi) }}
{{ data_warning(instruments.gabi) }}
{{ issues_banner() }}

## Release Data

{{ instrument_description(instruments.gabi) }}

## Raw BIDS
The current release includes the raw BIDS data for infant HR data, including HR, SpO2, and RR along with their respective measures of reliability, timestamps, and metadata.

<pre class="folder-tree">
<span><a href="../../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>
hbcd/
└── rawdata/ 
    └── sub-[ID]
        └── ses-[V0X]
            └── beh/
                ├── *_task-rest_acq-HeartRateSensor_recording-plx_beh.json
                ├── *_task-rest_acq-HeartRateSensor_recording-plx_beh.tsv.gz
                ├── *_task-rest_acq-HeartRateSensor_recording-temperature_beh.json
                └── *_task-rest_acq-HeartRateSensor_recording-temperature_beh.tsv.gz
</pre>


## Derivatives

<!-- ##### Participant Count by Visit -->
<!-- 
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
</pre> -->


<!-- <pre class="folder-tree">
<span><a href="../../../help/resources/#how-to-read-file-trees"><i class="fa fa-circle-info"></i> How To Read File Trees →</a></span>
hbcd/
└── rawdata/ 
    └── sub-[ID]
        └── ses-[V0X]
            └── beh/
                ├── *_task-rest_acq-HeartRateSensor_recording-plx_beh.json
                ├── *_task-rest_acq-HeartRateSensor_recording-plx_beh.tsv.gz
                ├── *_task-rest_acq-HeartRateSensor_recording-temperature_beh.json
                └── *_task-rest_acq-HeartRateSensor_recording-temperature_beh.tsv.gz
</pre> -->


<table class="table-no-vertical-lines">
<tbody>
<tr>
<th></th>
<td><b>Visit 3</b></td>
<td><b>Visit 4</b></td>
<td><b>Visit 6</b></td>
</tr>
<tr>
<th>HBCD-ECG Participant Count</th>
<td>2,795</td>
<td>1,846</td>
<td>713</td>
</tr>
</tbody>
</table>


---

{{ references(instruments.gabi) }}
