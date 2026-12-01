# AGENTS.md

## Overview

This project implements a domain-specific DCAT-AP profile for mass spectrometry (MS), including a lenient legacy profile and a stricter MIChI profile. The modular LinkML schemas under `src/ms_dcat_ap/schema/` are the source for generated Python models, project artifacts, documentation, and validation rules.

---

## Architecture & Schema Design

### Modular Schema Architecture (`src/ms_dcat_ap/schema/`)
- **Topic-based Modularization:** To keep the schema clean and maintainable, classes, enums, and related slots are organized modularly into separate YAML files by topic or domain concept.
- **Profile entry points:** `ms_dcat_ap_legacy.yaml` and `ms_dcat_ap_michi.yaml` import the shared domain modules and define profile-specific constraints.
- **External imports:** Prefer direct, prefixed URL imports where LinkML can resolve them (for example, `dcatap_plus:latest/schema/dcat_ap_plus`). Keep `chemical_entities_ap.yaml`, `material_entities_ap.yaml`, and `chemical_reaction_ap.yaml` as forwarding schemas: they resolve bare module imports made by ChemDCAT-AP schemas to the corresponding published upstream schemas. Do not remove these unless the upstream imports or the import-resolution setup changes.

### Two Profiles: Legacy and MIChI
- **`ms_dcat_ap_legacy.yaml`** is the lenient profile for compatibility with existing datasets.
- **`ms_dcat_ap_michi.yaml`** is the stricter profile and requires the applicable MIChI fields.
- Both profiles share the topic modules. Where a class needs different constraints in each profile, define its profile-specific version in the entry point; keep common definitions and slots in the relevant topic module.

### Generated Artifacts
- **Python Data Models (`src/ms_dcat_ap/datamodel/`):** Generated legacy dataclass and Pydantic models, plus the MIChI Pydantic model.
- **Project Artifacts (`project/`):**
  - Generated Java, TypeScript, OWL, and JSON-Schema definitions. **Never edit manually; always regenerate!**
- **Documentation (`docs/`):**
  - Schema documentation is generated into `docs/elements/` and built via MkDocs.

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
  - **Schema Files on Disk:** Use `snake_case` and name focused modules for their domain concept (e.g., `ms_dcat_ap_legacy.yaml`, `ms_sample_measurement_dataset.yaml`, `ms_sample.yaml`, `ms_instrument.yaml`, `ms_measurement.yaml`, `ms_dcat_ap_michi.yaml`).
  - **Classes:** Use `CamelCase` / `PascalCase` (e.g., `MSSampleMeasurementDataset`, `MassSpectrometer`, `SubstanceMSSample`).
  - **Slots & Attributes:** Use `snake_case` (e.g., `was_generated_by`, `is_about_entity`, `scan_polarity`, `mass_analyzer_type`).
  - **Enums & Permissible Values:** Enum classes in `CamelCase` ending with `Enum` (e.g., `ScanPolarityEnum`); permissible values in `snake_case` (e.g., `positive_scan`, `negative_scan`).
- **Modularity & Single Responsibility:**
  - Keep domain concepts modular. When adding or refactoring classes and slots, organize them by topic in modular schema files rather than monolithic definitions.
- **Profile Consistency & DCAT-AP+ Alignment:**
  - Dataset classes should inherit from `Dataset` (`dcat:Dataset`) where appropriate.
  - For `MSSampleMeasurementDataset`, `was_generated_by` links to `MassSpectrometry` and is required; `is_about_entity` links to `MSSample` and is recommended in the legacy profile.
  - Whenever slots or classes are introduced or updated:
    - Define shared slots and baseline constraints in the relevant topic file; preserve legacy compatibility.
    - Apply stricter MIChI constraints in `ms_dcat_ap_michi.yaml` using `slot_usage` where the profile requires them.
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
    - All example files must follow `ClassName-###.yaml` (e.g., `MSSampleMeasurementDataset-001.yaml`), where `ClassName` matches a schema class (required by `linkml-run-examples`).
  - **Test configuration (`tests/profiles.py`):**
    - Use `tests/profiles.py` (`LEGACY_PROFILE`, `MICHI_PROFILE`, `PROFILES`) as the single source of truth for profile models, data paths, and file discovery in unit tests.
  - **Cross-profile validation:**
    - Every valid MIChI example should also parse under the legacy model.
    - Tests should cover both models, including MIChI rejecting data that omits its required fields while legacy remains permissive.
