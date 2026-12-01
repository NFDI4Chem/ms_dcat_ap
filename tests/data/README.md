# Example data for the legacy and MIChI profiles

This folder contains example data for testing and demonstrating the datamodels,
separated by profile:

## Profile Structures

### 1. `legacy/` (Base Profile `ms_dcat_ap_legacy.yaml`)
- `legacy/valid/`: Example data conforming to the base/legacy profile (e.g., MSBNK-IPB_Halle-PB001341 modular examples).
- `legacy/invalid/`: Counter-examples violating base profile schema rules.

### 2. `michi/` (Strict Profile `ms_dcat_ap_michi.yaml`)
- `michi/valid/`: Examples that validate against the current MIChI schema. They must also validate against the legacy schema.
- `michi/invalid/`: Counter-examples violating MIChI profile rules (e.g. missing required experimental/instrument metadata).

## Filename Conventions
The filenames of all example data must conform to the scheme `ClassName-###.yaml`
where `ClassName` must be the name of a class from the schema. "###" can be a number
or one or more other characters allowed in filenames. The class name is derived by
splitting at the first "-" and taking the part before the "-".
