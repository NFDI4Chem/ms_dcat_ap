# Mass spectrometry data model

MS-DCAT-AP describes research data at the measurement level. One dataset can cover several samples. Each measurement examines one sample and can produce many spectra. [Browse the schema reference](elements/index.md)

## Datasets

An `MSDataset` records which measurements generated the data and which samples the data describe. [MSDataset](elements/MSDataset.md)

- `was_generated_by` links to one or more measurements. It is required in both profiles.
- `is_about_entity` lists the identifiers of the samples covered by the dataset. It is recommended in both profiles.

## Measurements

A `MassSpectrometry` instance represents one acquisition. Its required `evaluated_entity` is the identifier of exactly one measured sample. Repeated acquisitions of the same sample have distinct measurement identifiers and share the same sample identifier. [MassSpectrometry](elements/MassSpectrometry.md)

The `carried_out_by` slot links the measurement to at most one mass spectrometer. This link is optional in legacy and required in MIChI. [MassSpectrometer](elements/MassSpectrometer.md)

## Samples

Both dataset and measurement records can reference any `MaterialSample` subtype, including one defined by an external schema. MS-DCAT-AP provides two types for describing samples locally.

- Use `MaterialMSSample` for a complex material such as a plant extract. [MaterialMSSample](elements/MaterialMSSample.md)
- Use `SubstanceMSSample` for a sample prepared to investigate one or more known compounds. Its `composed_of` slot identifies those compounds. [SubstanceMSSample](elements/SubstanceMSSample.md)

A mixture prepared from several samples receives its own sample identifier. Its preparation history belongs in the relevant sample schema.

### Solvent composition

Both profiles allow either sample type to omit `solvent`. When reported, each solvent constituent requires exactly one chemical identity in `composed_of`. Each entry has its own identifier. Its optional `has_quantitative_attribute` can record the volume fraction. If the ratio is unknown, omit the fractions in either profile. [SampleSolvent](elements/SampleSolvent.md)

This excerpt from the rutin reference solution shows methanol/water 70:30 (v/v).

```yaml
solvent:
  - id: https://example.org/samples/rutin-standard/solvent/methanol
    composed_of:
      - id: CHEBI:17790
        title: Methanol
    has_quantitative_attribute:
      - value: 0.7
        has_quantity_type: http://qudt.org/vocab/quantitykind/VolumeFraction
  - id: https://example.org/samples/rutin-standard/solvent/water
    composed_of:
      - id: CHEBI:15377
        title: Water
    has_quantitative_attribute:
      - value: 0.3
        has_quantity_type: http://qudt.org/vocab/quantitykind/VolumeFraction
```

## Validation profiles

The profiles share the same classes and relationships. Every record that satisfies MIChI also satisfies legacy.

- **Legacy** accepts historical records with sparse metadata. Unknown values can be omitted where the profile permits. [Legacy schema](schema/ms_dcat_ap_legacy.yaml)
- **MIChI** has stricter reporting requirements for current measurements. Coverage of the *General - post workshop (V0)* and *done-ESI* workbook sheets is under development. The workbook classifies individual fields as mandatory, recommended or optional. ESI-specific requirements apply to ESI measurements. [MIChI schema](schema/ms_dcat_ap_michi.yaml) · [Workbook mapping](michi_mapping.md)

## Schema organization

The two profile entry points are at the schema root. Shared definitions live in `common/`. Modules in `profiles/` use the suffixes `_legacy` and `_michi` for definitions with profile-specific constraints. The downloadable schemas follow the same directory layout.

Both profiles import ChemDCAT-AP through its `latest` alias. Schema generation and validation need access to the published imports and pick up the version selected by that alias. [ChemDCAT-AP documentation](https://nfdi-de.github.io/chem-dcat-ap/latest/)

### Naming conventions

- Class names use `PascalCase`.
- Slots and YAML module filenames use `snake_case`.
- Schema names and titles use `kebab-case`.
- Example data filenames follow `ClassName-###.yaml` so the validator can identify the target class.
