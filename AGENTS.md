# AGENTS.md

## Overview

This project implements a domain-specific DCAT-AP profile for mass spectrometry (MS), including a lenient legacy profile and a stricter MIChI profile. The modular LinkML schemas under `src/ms_dcat_ap/schema/` are the source for generated Python models, project artifacts, documentation, and validation rules.

---

## Architecture & Schema Design

### Schema Modules and Imports

- Place shared topic modules in `common/` and name them for the concepts they group. `ms_dataset.yaml` defines `MSDataset`. `ms_measurement.yaml` groups acquisition parameters, `ms_instrument.yaml` groups instrument attributes, and `ms_sample.yaml` defines the two MS sample types and solvent components.
- Keep the two profile entry points at the schema root. They contain schema metadata and imports. Shared definitions live in the topic modules. Each `profiles/ms_<topic>_<profile>.yaml` module adds the corresponding profile-specific definitions. Import one variant of each topic per profile so LinkML sees one definition per class and slot.
- Reuse the published ChemDCAT-AP and DCAT-AP+ schemas through their `latest` aliases. The MS sample module imports ChemDCAT-AP. Keep `chemical_entities_ap.yaml`, `material_entities_ap.yaml`, and `chemical_reaction_ap.yaml` at the schema root as import-only forwarders for tools that resolve upstream bare imports from the local schema directory. Use the same alias for the entry point and the forwarders.

### Profiles and MIChI Scope

- `legacy` uses `ms_dcat_ap_legacy.yaml` for historical datasets with sparse metadata. Use the MassBank record `MSBNK-IPB_Halle-PB001341` as a reference for the lower end of metadata availability. Leave unknown values absent where the profile permits.
- `michi` uses `ms_dcat_ap_michi.yaml` and targets full coverage of the agreed workbook scope, including mandatory, recommended, and optional fields. Require mandatory fields where they apply. ESI-specific requirements apply to ESI measurements.
- The initial workbook scope is the **General - post workshop (V0)** and **done-ESI** sheets of `Liquid MS MIChI.xlsx`. Workbook reporting levels classify individual fields. The current schema is a work in progress toward this coverage.
- Use the same meanings, slot shapes, and relationship targets in both profiles. Define shared slots in the relevant topic module when their constraints are identical, and apply stricter MIChI requirements in the corresponding MIChI topic variant. Every valid MIChI example must also validate under legacy.

### Core Classes and Relationships

| Class | Meaning and relationships |
| --- | --- |
| `MSDataset` | A `Dataset` with one or more `MassSpectrometry` activities linked by required `was_generated_by`. Recommended `is_about_entity` can reference multiple `MaterialSample` instances. |
| `MassSpectrometry` | One acquisition as a `DataGeneratingActivity`. Required `evaluated_entity` identifies the measured `MaterialSample`. `carried_out_by` links to at most one `MassSpectrometer`, required under MIChI. A measurement can produce many spectra. Model metadata at measurement level. |
| `MassSpectrometer` | A concrete `Device` that can be used by multiple measurements. |
| `MaterialMSSample` | A `MaterialSample` subtype for complex MS samples. |
| `SubstanceMSSample` | A `SubstanceSample` subtype for MS samples with one or more known compounds. |

Both MS sample types use the optional slot `solvent` to describe each constituent as a `SampleSolvent` derived from `DissolvingSubstance`. Each entry has its own ID, exactly one chemical identity in `composed_of`, and optional quantitative attributes for known volume fractions. Sample relationships also accept identifiers for externally defined `MaterialSample` subtypes.

A mixture is a new sample with its own identifier. Its preparation and provenance belong to the relevant sample schema. A dataset with different samples can link to their respective measurements and refer to the samples themselves.

### Generated Artifacts
- **Python Data Models (`src/ms_dcat_ap/datamodel/`):** Generated legacy dataclass and Pydantic models, plus the MIChI Pydantic model.
- **Project Artifacts (`project/`):**
  - Generated Java, TypeScript, OWL, and JSON-Schema definitions. **Never edit manually; always regenerate!**
- **Documentation (`docs/`):**
  - Schema documentation is generated into `docs/elements/` and built via MkDocs. `just gen-doc` copies the YAML files into the Git-ignored `docs/schema/` directory and preserves the source directory layout.

---

## Developer Workflows

- **Command Overview:**
  - Use the [`just`](https://github.com/casey/just) tool for all build, test, and generation tasks.
  - `just` or `just --list` shows all available commands.
- **Typical Workflows:**
  - **Generate artifacts:**
    - `just gen-project` (generates project artifacts and Python models for both profiles)
    - `just gen-python` (generates only the Python data models)
    - `just gen-doc` (generates schema documentation in Markdown)
    - `just site` (generates project artifacts and schema documentation)
  - **Run tests:**
    - `just test` (runs schema validation, pytest test suite, and example checks for both profiles)
    - `just test-examples` (runs LinkML example validation for both `legacy` and `michi`)
    - `just test-examples-legacy` / `just test-examples-michi` (runs example validation for one profile)
  - **Linter:**
    - `just lint` (runs LinkML linter on `src/ms_dcat_ap/schema/`)
  - **View docs locally:**
    - `just testdoc` (generates docs and starts local MkDocs server)
  - **Deployment:**
    - `just deploy` (publishes documentation to GitHub Pages)
  - **Install dependencies:**
    - `just install` (syncs dev dependencies with `uv`)

---

## Conventions & Rules for AI Agents

- **Naming Conventions:**
  - **Schema Names (`name:` and `title:` in YAML):** Use `kebab-case` (e.g., `ms-dcat-ap-legacy`, `ms-dataset`, `ms-sample`, `ms-instrument`, `ms-measurement`, `ms-dcat-ap-michi`).
  - **Schema files:** Use `snake_case` and name modules for their domain concept, for example `ms_dataset.yaml` and `ms_measurement.yaml`.
  - **Classes:** Use PascalCase, for example `MSDataset`, `MassSpectrometry`, `MaterialMSSample`, and `MassSpectrometer`.
  - **Slots and attributes:** Use `snake_case`, for example `was_generated_by` and `scan_polarity`.
  - **Enums and permissible values:** Use PascalCase ending in `Enum` for enum names, for example `ScanPolarityEnum`. Use `snake_case` for permissible values, for example `positive_scan`.
- **Generated Artifacts:**
  - Treat schema YAML in `src/ms_dcat_ap/schema/` as the source for model definitions. Do not manually edit generated files in `src/ms_dcat_ap/datamodel/` or `project/`; regenerate them instead.
  - When changing schemas, update relevant examples/tests and run `just gen-project` and `just test`.
- **Ontology & Vocabulary Referencing:**
  - Reuse suitable DCAT-AP+ and ChemDCAT-AP classes and terms where applicable.
  - For new slots, prefer an appropriate established ontology term (for example, `MS:`, `CHMO:`, `OBI:`, or `CHEBI:`) when one exists.
- **Example Data & Test Structure:**
  - **Profile-separated test data (`tests/data/`):**
    - `tests/data/legacy/valid/` & `tests/data/legacy/invalid/`: Examples and counter-examples for `ms_dcat_ap_legacy.yaml`.
    - `tests/data/michi/valid/` & `tests/data/michi/invalid/`: Examples and counter-examples for `ms_dcat_ap_michi.yaml`.
  - **File naming convention:**
    - All example files must follow `ClassName-###.yaml` (e.g., `MSDataset-001.yaml`), where `ClassName` matches a schema class (required by `linkml-run-examples`).
  - **Test configuration (`tests/profiles.py`):**
    - Use `tests/profiles.py` (`LEGACY_PROFILE`, `MICHI_PROFILE`, `PROFILES`) as the single source of truth for profile models, data paths, and file discovery in unit tests.
  - **Cross-profile validation:**
    - Every valid MIChI example must also parse under the legacy model.
    - Tests should cover both models, including MIChI rejecting data that omits its required fields while legacy remains permissive.
