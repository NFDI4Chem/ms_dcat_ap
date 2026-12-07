# Liquid MS MIChI mapping

This table tracks the two agreed sheets in the Liquid MS MIChI workbook. Row numbers identify workbook entries, including entries without a field number. Cardinalities are transcribed from the workbook. `1.0` means exactly one, and a dash indicates a blank cell. Where the workbook distinguishes recommended and optional fields by color, the table records that distinction. Workbook reporting levels apply to individual fields.

**Implemented** means the current schema covers the entry. **Partial** means a corresponding field exists and some semantics or constraints still need work. **Open** means the mapping is proposed or needs a decision. **Group** identifies a workbook heading whose children are mapped separately. LinkML defines the actual validation rules. Mandatory entries apply to `michi` in the relevant context, while `legacy` can accept incomplete metadata.

## General - post workshop (V0)

| Row / field | Workbook property | Cardinality / applicability | LinkML target and status |
| --- | --- | --- | --- |
| 8 / 1.0 | Mass Spectrometry Assay | 1.0 per assay | **Implemented.** `MassSpectrometry` describes one acquisition. `MSDataset.was_generated_by` can reference several acquisitions. |
| 9 / — | mass spectrometry type | 1–n | **Open.** Evaluate a controlled technique classification on `MassSpectrometry`. |
| 10 / 1.1 | MS Sample | 1.0 per measurement | **Implemented.** `MassSpectrometry.evaluated_entity` references one `MaterialSample`, including `MSSample` and external subtypes. |
| 11 / 1.1.1 | Analysed Compound and/or Sample preparation | Analysed Compound 1–n and/or Sample 1 | **Partial.** `SubstanceMSSample.composed_of` describes known compounds. Preserve the sample reference for preparation history in its source schema. The workbook's alternatives and compound identifiers need review. |
| 12 / 1.1.1.1 | Concentration of analyte | 0–n, recommended | **Partial.** `SubstanceMSSample.has_concentration` exists. The concentration needs to identify the analyte within the sample. |
| 13 / 1.1.2 | Solvent | 1–n | **Partial.** `MSSample.solvent` is currently single-valued and required in MIChI only for `MSSample` and its subtypes. Decide how to represent mixtures and externally typed samples. |
| 14 / 1.1.2.1 | Solvent Volume/Volume Ratio | 1–n when solvent is specified | **Open.** Associate the dimensionless ratio with the corresponding solvent component. |
| 15 / 1.1.3 | Injection volume | 1.0 | **Partial.** `MSSample.injection_volume` exists. A measurement-level field would allow different injections of the same sample and apply to external sample types. |
| 16 / 1.2 | Instrument | 1.0 | **Implemented.** `MassSpectrometry.carried_out_by` references one `MassSpectrometer` in MIChI. |
| 17 / 1.2.1 | Manufacturer | 1.0 | **Implemented.** `MassSpectrometer.manufacturer`. |
| 18 / 1.2.2 | Model | 1.0 | **Implemented.** `MassSpectrometer.model`. |
| 19 / 1.2.3 | Mass analyzer type | 1.0 | **Implemented.** `MassSpectrometer.mass_analyzer_type`. |
| 20 / 1.2.4 | Ionization type | 1.0 | **Partial.** `MassSpectrometer.ionization_type` exists. Distinguish the device's capabilities from the ionization method used for a particular measurement. |
| 21 / 1.2.5 | Detector type | 0–1, optional | **Implemented.** `MassSpectrometer.detector_type`. |
| 22 / 1.2.6 | Notes | 0–1, optional | **Open.** Check whether the inherited `MassSpectrometer.description` fits the intended instrument notes. |
| 23 / 1.3 | Software | 0–n | **Open.** Reuse an upstream software entity where suitable. Associate it with acquisition or processing according to its purpose. |
| 24 / 1.3.1 | Software purpose | 0–1 per software entry, recommended | **Open.** Record the role of software in the relevant activity. |
| 25 / 1.3.2 | Software name | 0–1 per software entry, recommended | **Open.** Map to the name or title of the software entity. |
| 26 / 1.3.3 | Software version | 0–1 per software entry, recommended | **Open.** Map to the version of the software used. |
| 27 / 1.4 | Acquisition Parameters | 1–n | **Group.** The current schema puts acquisition slots on `MassSpectrometry`. Clarify whether the workbook cardinality refers to distinct settings within a run. |
| 28 / 1.4.1 | Acquisition mode | 1.0 per parameter set | **Partial.** `MassSpectrometry.acquisition_mode` is a single value required in MIChI. Clarify how to represent changes within one acquisition. |
| 29 / 1.4.2 | Scan polarity | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_polarity` supports positive or negative polarity. Polarity switching needs a measurement-level representation. |
| 30 / 1.4.3 | Scan window lower limit | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_window_lower_limit` is a single value required in MIChI. Clarify how to record distinct windows within a run. |
| 31 / 1.4.4 | Scan window upper limit | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_window_upper_limit` is a single value required in MIChI. Keep the two bounds associated when recording distinct windows. |
| 32 / 1.4.5 | MS1 median cycle frequency | 0–1, optional | **Open.** Add a measurement-level quantitative attribute once the quantity and unit are agreed. |
| 33 / — | Temperature | — | **Open.** Identify what was measured, its unit, and whether it applies to the whole acquisition or to a component. |
| 34 / 1.5 | Data Processing | 0–1 | **Group.** Evaluate a processing activity using the upstream `DataAnalysis` pattern. |
| 35 / 1.5.1 | Low intensity data point removal | 0–1 when processing is described, recommended | **Open.** Record the intensity threshold and its unit on the processing activity. |
| 36 / 1.5.2 | Level of identification confidence | 0–n when processing is described, recommended | **Open.** Associate confidence with each analyte identification. |
| 37 / 1.5.2.1 | Level of identification confidence standard | 1.0 per confidence entry | **Open.** Reference the standard used for the reported confidence level. |
| 38 / 1.5.3 | Spectrum representation | 0–1 when processing is described, recommended | **Open.** Classify the representation at measurement or output level where it is meaningful for the run. |
| 39 / 1.5.4 | Base peak m/z | 0–1 when processing is described, recommended | **Open.** Clarify which measurement-level summary the workbook calls for. Base peak m/z normally varies by spectrum. |
| 40 / 1.5.5 | Base peak intensity | 0–1 when processing is described, recommended | **Open.** Clarify the run-level summary and its unit, keeping it paired with the corresponding base peak m/z. |

## done-ESI

This sheet applies when the acquisition uses electrospray ionisation. The proposed targets use a source description for hardware and acquisition settings for the conditions used in a particular run. Both targets still need schema definitions.

| Row / field | Workbook property | Cardinality / applicability | LinkML target and status |
| --- | --- | --- | --- |
| 8 / 1.A | Electrospray Ionisation (ESI) | 1.0 in the ESI context | **Open.** Link the ESI technique classification to `MassSpectrometry` and use it to identify when ESI requirements apply. |
| 9 / 1.A.1 | Instrument | 0–1 | **Group.** Describe the ESI source hardware associated with the instrument used. |
| 10 / 1.A.1.1 | Interface manufacturer | —, red fill | **Open.** Record the interface manufacturer in the ESI source description. |
| 11 / 1.A.1.2 | Interface model | —, red fill | **Open.** Record the interface model in the ESI source description. |
| 12 / 1.A.1.3 | Sprayer type | —, red fill | **Open.** Record the sprayer type in the ESI source description. |
| 13 / 1.A.1.4 | Sprayer manufacturer | —, red fill | **Open.** Record the sprayer manufacturer in the ESI source description. |
| 14 / 1.A.1.5 | Sprayer model | —, red fill | **Open.** Record the sprayer model in the ESI source description. |
| 15 / 1.A.2 | Acquisition Parameters | — | **Group.** Describe the ESI settings used in the acquisition. |
| 16 / 1.A.2.1 | Supply type | 1.0, red fill | **Open.** Use a controlled electrospray supply type. Confirm the intended requirement because the numeric cardinality and fill differ. |
| 17 / 1.A.2.2 | tip voltage | 1.0 | **Open.** Record the tip voltage as a quantity in volts in the ESI settings. |
| 18 / 1.A.2.3 | cone voltage | 1.0 | **Open.** Record the cone voltage as a quantity in volts and clarify applicability when the source has no cone. |
| 19 / 1.A.2.4 | acceleration voltage | 1.0 | **Open.** Record the acceleration voltage as a quantity in volts and clarify applicability by instrument design. |
| 20 / 1.A.2.5 | nebulization gas | 0–n, recommended | **Open.** Reference the gas types used for nebulization in the ESI settings. |
| 21 / 1.A.2.6 | nebulization gas flow rate | 0–1, recommended | **Open.** Record the nebulization gas volumetric flow rate with its unit. |
| 22 / 1.A.2.7 | cone gas | 0–n, recommended | **Open.** Reference the gas types used as cone gas in the ESI settings. |
| 23 / 1.A.2.8 | cone gas flow rate | 0–1, recommended | **Open.** Record the cone gas volumetric flow rate with its unit. |
| 24 / 1.A.2.9 | source temperature | 1.0 | **Open.** Record the source temperature as a quantity in kelvin in the ESI settings. |

[Browse the schema reference](elements/index.md)
