# Liquid MS MIChI mapping

These tables track the two agreed sheets in the Liquid MS MIChI workbook. The `No.` column gives the field number from the workbook. Cardinalities are transcribed from the workbook. `1.0` means exactly one, and a dash indicates a blank cell. Where the workbook distinguishes recommended and optional fields by color, the table records that distinction. Workbook reporting levels apply to individual fields.

**Implemented** means the schema covers the agreed profile requirement. The mapping notes any differences from the workbook. **Partial** means a corresponding field exists and some semantics or constraints still need work. **Open** means the mapping is proposed or needs a decision. **Group** identifies a workbook heading whose children are mapped separately. LinkML defines the actual validation rules. The cardinality column records workbook requirements. The final column describes how each profile applies them.

## General - post workshop (V0)

| No. | Workbook property | Cardinality / applicability | LinkML target and status |
| --- | --- | --- | --- |
| 1.0 | Mass Spectrometry Assay | 1.0 per assay | **Implemented.** `MassSpectrometry` describes one acquisition. `MSDataset.was_generated_by` can reference several acquisitions. |
| — | mass spectrometry type | 1–n | **Open.** Evaluate a controlled technique classification on `MassSpectrometry`. |
| 1.1 | MS Sample | 1.0 per measurement | **Implemented.** `MassSpectrometry.evaluated_entity` references one `MaterialSample`, including the two MS sample types and external subtypes. |
| 1.1.1 | Analysed Compound and/or Sample preparation | Analysed Compound 1–n and/or Sample 1 | **Implemented.** Both profiles identify each sample by one `MaterialSample.id`. A `MaterialMSSample` can describe a complex sample without naming its compounds. A `SubstanceMSSample` requires one or more known compounds in `composed_of` (`ChemicalEntity`). The sample URI can lead to preparation history in its source schema. The workbook lists molfile, ChEBI and PubChem alternatives. The profile does not validate those export formats or ChEBI leaf membership. |
| 1.1.1.1 | Concentration of analyte | 0–n, recommended | **Partial.** Report known values on `SubstanceMSSample.has_concentration`. Both profiles allow omission. The workbook calls for concentration in quantitative MS and specifies unit families. The profiles do not enforce those conditions or link each concentration to an individual compound in a mixture. |
| 1.1.2 | Solvent | 1–n | **Implemented.** Both profiles allow either MS sample type to omit `solvent` (0–n). Each reported `SampleSolvent` requires its own ID and exactly one `ChemicalEntity` in `composed_of`. For a solid sample prepared without a solvent, omit the slot. The workbook allows an explicit “None” and specifies ChEBI leaf identifiers. The schema does not distinguish omission reasons or check ChEBI leaf membership. |
| 1.1.2.1 | Solvent Volume/Volume Ratio | 1–n when solvent is specified | **Implemented.** Both profiles accept unknown fractions even when a solvent is listed. Report known fractions via `SampleSolvent.has_quantitative_attribute` with QUDT quantity kind `VolumeFraction`. The workbook example of 90 for water corresponds to 0.9 in the schema convention. The generic attribute does not enforce fraction bounds or their sum. |
| 1.1.3 | Injection volume | 1.0 | **Implemented.** Both MS sample types record `injection_volume` as a `Volume` on the sample (0–1 in legacy, exactly one in MIChI). The workbook specifies a litre-based unit. The MS profiles do not enforce that unit family. |
| 1.2 | Instrument | 1.0 | **Implemented.** `MassSpectrometry.carried_out_by` references one `MassSpectrometer` in MIChI. |
| 1.2.1 | Manufacturer | 1.0 | **Implemented.** `MassSpectrometer.manufacturer`. |
| 1.2.2 | Model | 1.0 | **Implemented.** `MassSpectrometer.model`. |
| 1.2.3 | Mass analyzer type | 1.0 | **Implemented.** `MassSpectrometer.mass_analyzer_type`. |
| 1.2.4 | Ionization type | 1.0 | **Partial.** `MassSpectrometer.ionization_type` exists. Distinguish the device's capabilities from the ionization method used for a particular measurement. |
| 1.2.5 | Detector type | 0–1, optional | **Implemented.** `MassSpectrometer.detector_type`. |
| 1.2.6 | Notes | 0–1, optional | **Open.** Check whether the inherited `MassSpectrometer.description` fits the intended instrument notes. |
| 1.3 | Software | 0–n | **Open.** Reuse an upstream software entity where suitable. Associate it with acquisition or processing according to its purpose. |
| 1.3.1 | Software purpose | 0–1 per software entry, recommended | **Open.** Record the role of software in the relevant activity. |
| 1.3.2 | Software name | 0–1 per software entry, recommended | **Open.** Map to the name or title of the software entity. |
| 1.3.3 | Software version | 0–1 per software entry, recommended | **Open.** Map to the version of the software used. |
| 1.4 | Acquisition Parameters | 1–n | **Group.** The current schema puts acquisition slots on `MassSpectrometry`. Clarify whether the workbook cardinality refers to distinct settings within a run. |
| 1.4.1 | Acquisition mode | 1.0 per parameter set | **Partial.** `MassSpectrometry.acquisition_mode` is a single value required in MIChI. Clarify how to represent changes within one acquisition. |
| 1.4.2 | Scan polarity | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_polarity` supports positive or negative polarity. Polarity switching needs a measurement-level representation. |
| 1.4.3 | Scan window lower limit | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_window_lower_limit` is a single value required in MIChI. Clarify how to record distinct windows within a run. |
| 1.4.4 | Scan window upper limit | 1.0 per parameter set | **Partial.** `MassSpectrometry.scan_window_upper_limit` is a single value required in MIChI. Keep the two bounds associated when recording distinct windows. |
| 1.4.5 | MS1 median cycle frequency | 0–1, optional | **Open.** Add a measurement-level quantitative attribute once the quantity and unit are agreed. |
| — | Temperature | — | **Open.** Identify what was measured, its unit, and whether it applies to the whole acquisition or to a component. |
| 1.5 | Data Processing | 0–1 | **Group.** Evaluate a processing activity using the upstream `DataAnalysis` pattern. |
| 1.5.1 | Low intensity data point removal | 0–1 when processing is described, recommended | **Open.** Record the intensity threshold and its unit on the processing activity. |
| 1.5.2 | Level of identification confidence | 0–n when processing is described, recommended | **Open.** Associate confidence with each analyte identification. |
| 1.5.2.1 | Level of identification confidence standard | 1.0 per confidence entry | **Open.** Reference the standard used for the reported confidence level. |
| 1.5.3 | Spectrum representation | 0–1 when processing is described, recommended | **Open.** Classify the representation at measurement or output level where it is meaningful for the run. |
| 1.5.4 | Base peak m/z | 0–1 when processing is described, recommended | **Open.** Clarify which measurement-level summary the workbook calls for. Base peak m/z normally varies by spectrum. |
| 1.5.5 | Base peak intensity | 0–1 when processing is described, recommended | **Open.** Clarify the run-level summary and its unit, keeping it paired with the corresponding base peak m/z. |

## done-ESI

This sheet applies when the acquisition uses electrospray ionisation. The proposed targets use a source description for hardware and acquisition settings for the conditions used in a particular run. Both targets still need schema definitions.

| No. | Workbook property | Cardinality / applicability | LinkML target and status |
| --- | --- | --- | --- |
| 1.A | Electrospray Ionisation (ESI) | 1.0 in the ESI context | **Open.** Link the ESI technique classification to `MassSpectrometry` and use it to identify when ESI requirements apply. |
| 1.A.1 | Instrument | 0–1 | **Group.** Describe the ESI source hardware associated with the instrument used. |
| 1.A.1.1 | Interface manufacturer | —, red fill | **Open.** Record the interface manufacturer in the ESI source description. |
| 1.A.1.2 | Interface model | —, red fill | **Open.** Record the interface model in the ESI source description. |
| 1.A.1.3 | Sprayer type | —, red fill | **Open.** Record the sprayer type in the ESI source description. |
| 1.A.1.4 | Sprayer manufacturer | —, red fill | **Open.** Record the sprayer manufacturer in the ESI source description. |
| 1.A.1.5 | Sprayer model | —, red fill | **Open.** Record the sprayer model in the ESI source description. |
| 1.A.2 | Acquisition Parameters | — | **Group.** Describe the ESI settings used in the acquisition. |
| 1.A.2.1 | Supply type | 1.0, red fill | **Open.** Use a controlled electrospray supply type. Confirm the intended requirement because the numeric cardinality and fill differ. |
| 1.A.2.2 | tip voltage | 1.0 | **Open.** Record the tip voltage as a quantity in volts in the ESI settings. |
| 1.A.2.3 | cone voltage | 1.0 | **Open.** Record the cone voltage as a quantity in volts and clarify applicability when the source has no cone. |
| 1.A.2.4 | acceleration voltage | 1.0 | **Open.** Record the acceleration voltage as a quantity in volts and clarify applicability by instrument design. |
| 1.A.2.5 | nebulization gas | 0–n, recommended | **Open.** Reference the gas types used for nebulization in the ESI settings. |
| 1.A.2.6 | nebulization gas flow rate | 0–1, recommended | **Open.** Record the nebulization gas volumetric flow rate with its unit. |
| 1.A.2.7 | cone gas | 0–n, recommended | **Open.** Reference the gas types used as cone gas in the ESI settings. |
| 1.A.2.8 | cone gas flow rate | 0–1, recommended | **Open.** Record the cone gas volumetric flow rate with its unit. |
| 1.A.2.9 | source temperature | 1.0 | **Open.** Record the source temperature as a quantity in kelvin in the ESI settings. |

[Browse the schema reference](elements/index.md)
