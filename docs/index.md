# Mass spectrometry data model

An [MSDataset](elements/MSDataset.md) collects data from one or more measurements. Each [MassSpectrometry](elements/MassSpectrometry.md) instance represents one acquisition on a [MassSpectrometer](elements/MassSpectrometer.md). A measurement can produce many spectra. Repeated measurements of the same sample have separate identifiers.

| From | Relationship | To |
| --- | --- | --- |
| MSDataset | `was_generated_by` | One or more MassSpectrometry activities |
| MassSpectrometry | `carried_out_by` | The MassSpectrometer used for this measurement |
| MassSpectrometry | `evaluated_entity` | The MaterialSample examined in this measurement |
| MSDataset | `is_about_entity` | The MaterialSample or samples described by the dataset |

Use sample identifiers in both sample relationships. [MSSample](elements/MSSample.md) specializes MaterialSample with MS sample metadata. An external profile can supply another MaterialSample subtype, such as EnvironmentalSample. A mixture has its own sample identifier. Its preparation history belongs to the sample schema.

## Profiles and naming

Use [legacy](schema/ms_dcat_ap_legacy.yaml) for historical records with limited metadata and [michi](schema/ms_dcat_ap_michi.yaml) for current records with stricter requirements. Both profiles use the same classes and relationships. MIChI reporting levels describe individual fields.

Class names use PascalCase, slots and YAML filenames use snake_case, and schema names and titles use kebab-case. Example filenames follow `ClassName-###.yaml`, for example `MSDataset-001.yaml`.

Both profiles resolve ChemDCAT-AP through its `latest` alias in the MS sample module. Schema generation and validation need access to the published imports. When upstream changes the alias, both profiles use the newly selected version. [ChemDCAT-AP documentation](https://nfdi-de.github.io/chem-dcat-ap/latest/)

[Browse the schema reference](elements/index.md)
