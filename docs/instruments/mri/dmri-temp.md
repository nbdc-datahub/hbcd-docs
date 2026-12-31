Full table of model parameters

The table below summarizes the QSIRecon parametric microstructure maps generated for HBCD. 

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
