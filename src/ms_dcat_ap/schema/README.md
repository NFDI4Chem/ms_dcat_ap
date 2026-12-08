# LinkML schemas

Use `ms_dcat_ap_legacy.yaml` for historical records and `ms_dcat_ap_michi.yaml` for the stricter MIChI profile. Both entry points are at the schema root. They import shared definitions from `common/` and profile variants from `profiles/`.

| Module | Contents |
| --- | --- |
| `common/ms_dataset.yaml` | `MSDataset` and its provenance and sample relationships |
| `common/ms_measurement.yaml` | Acquisition parameters |
| `common/ms_instrument.yaml` | Mass spectrometer attributes |
| `common/ms_sample.yaml` | `MaterialMSSample`, `SubstanceMSSample`, `SampleSolvent`, and the ChemDCAT-AP import |

The entry points import the topic modules for their profile. The `_legacy.yaml` and `_michi.yaml` topic variants define `MassSpectrometry`, `MassSpectrometer`, and the sample slot `injection_volume` with the applicable constraints.

Use `MaterialMSSample` for complex samples and `SubstanceMSSample` for samples used to investigate known compounds. When migrating a scalar solvent identifier, create one `SampleSolvent` entry with its own ID and place the chemical identifier in its single `composed_of` entry. For a known volume fraction, include a `has_quantitative_attribute` list entry with QUDT quantity kind `VolumeFraction` and a value between 0 and 1. Both profiles allow omission of the solvent list or of a constituent’s volume fraction.

The three ChemDCAT-AP forwarding files at the schema root resolve upstream module imports for LinkML tools and use the same `latest` alias as the ChemDCAT-AP entry point.

`just gen-doc` copies the YAML files and preserves the subdirectory layout so the published schemas resolve the same imports.

[Data model, relationships, and conventions](../../../docs/index.md)
