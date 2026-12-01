"""Tests that instantiate an MSDataset programmatically.

This exercises the generated pydantic data model and serves as a usage
example for downstream consumers of the schema.
"""
from __future__ import annotations

import pytest

from ms_dcat_ap.datamodel.ms_dcat_ap_legacy_pydantic import (
    AcquisitionMode,
    DetectorType,
    IonizationType,
    Manufacturer,
    MassAnalyzerType,
    MassSpectrometer,
    MassSpectrometry,
    Model,
    MSDataset,
    ScanPolarity,
    ScanPolarityEnum,
    ScanWindowLowerLimit,
    ScanWindowUpperLimit,
    Standard,
)


SAMPLE_IRI = "https://example.org/ms-dcat-ap/samples/caffeine-std-10uM"
INSTRUMENT_IRI = "https://example.org/ms-dcat-ap/instruments/qexactive-001"
ACTIVITY_IRI = "https://example.org/ms-dcat-ap/activities/caffeine-msrun-001"
DATASET_IRI = "https://example.org/ms-dcat-ap/datasets/caffeine-001"


def _sample_ref() -> str:
    """Return the IRI reference to the sample described elsewhere."""
    return SAMPLE_IRI


def _build_instrument() -> MassSpectrometer:
    """Construct a fully populated MassSpectrometer."""
    return MassSpectrometer(
        id=INSTRUMENT_IRI,
        manufacturer=Manufacturer(value="Thermo Fisher Scientific"),
        model=Model(value="Q Exactive"),
        mass_analyzer_type=MassAnalyzerType(value="orbitrap"),
        ionization_type=IonizationType(value="electrospray ionization"),
        detector_type=DetectorType(value="inductive detector"),
    )


def _build_activity() -> MassSpectrometry:
    """Construct the MassSpectrometry activity that produced the dataset."""
    return MassSpectrometry(
        id=ACTIVITY_IRI,
        carried_out_by=[INSTRUMENT_IRI],
        evaluated_entity=_sample_ref(),
        acquisition_mode=AcquisitionMode(value="DDA"),
        scan_polarity=ScanPolarity(value=ScanPolarityEnum.positive_scan),
        scan_window_lower_limit=ScanWindowLowerLimit(
            value=100.0,
            has_quantity_type="qudt:DimensionlessRatio",
            unit="unit:NUM",
        ),
        scan_window_upper_limit=ScanWindowUpperLimit(
            value=1500.0,
            has_quantity_type="qudt:DimensionlessRatio",
            unit="unit:NUM",
        ),
    )


def _build_dataset() -> MSDataset:
    """Construct the full MSDataset."""
    return MSDataset(
        id=DATASET_IRI,
        title=["MS measurement of a 10 uM caffeine standard solution"],
        description=[
            "Positive-mode ESI mass spectrum of a 10 uM caffeine standard "
            "solution measured on a Thermo Q-Exactive Orbitrap."
        ],
        conforms_to=[
            Standard(
                title="MIChI MS Profile",
                description="https://w3id.org/NFDI4Chem/ms-dcat-ap/profiles/michi",
            )
        ],
        was_generated_by=[ACTIVITY_IRI],
        is_about_entity=[_sample_ref()],
    )


def test_instantiate_ms_dataset() -> None:
    """A fully populated MSDataset can be instantiated."""
    ds = _build_dataset()

    # Top-level dataset metadata
    assert ds.id == DATASET_IRI
    assert ds.title == ["MS measurement of a 10 uM caffeine standard solution"]
    assert len(ds.description) == 1
    assert ds.is_about_entity == [SAMPLE_IRI]
    assert ds.conforms_to is not None
    assert len(ds.conforms_to) == 1
    assert ds.conforms_to[0].title == "MIChI MS Profile"
    assert (
        ds.conforms_to[0].description
        == "https://w3id.org/NFDI4Chem/ms-dcat-ap/profiles/michi"
    )

    # Provenance: exactly one MassSpectrometry activity IRI
    assert ds.was_generated_by == [ACTIVITY_IRI]

    # Instantiate activity and verify its properties
    activity = _build_activity()
    assert activity.id == ACTIVITY_IRI
    assert activity.evaluated_entity == SAMPLE_IRI

    # Acquisition parameters
    assert activity.acquisition_mode.value == "DDA"
    assert activity.scan_polarity.value == ScanPolarityEnum.positive_scan
    assert activity.scan_window_lower_limit.value == pytest.approx(100.0)
    assert activity.scan_window_upper_limit.value == pytest.approx(1500.0)

    # Instrument reference and instrument properties
    assert activity.carried_out_by == [INSTRUMENT_IRI]
    instrument = _build_instrument()
    assert instrument.id == INSTRUMENT_IRI
    assert instrument.manufacturer.value == "Thermo Fisher Scientific"
    assert instrument.model.value == "Q Exactive"
    assert instrument.mass_analyzer_type.value == "orbitrap"
    assert instrument.ionization_type.value == "electrospray ionization"
    assert instrument.detector_type is not None
    assert instrument.detector_type.value == "inductive detector"


def test_dataset_round_trips_to_dict() -> None:
    """The instantiated dataset can be serialised to a plain Python dict."""
    ds = _build_dataset()
    dumped = ds.model_dump(exclude_none=True)

    assert dumped["id"] == DATASET_IRI
    assert dumped["was_generated_by"] == [ACTIVITY_IRI]
    assert dumped["is_about_entity"] == [SAMPLE_IRI]


def test_instantiate_legacy_minimal_dataset() -> None:
    """A minimal legacy dataset omitting recommended fields can be instantiated."""
    minimal_instrument = MassSpectrometer(
        id=INSTRUMENT_IRI,
        model=Model(value="API QSTAR Pulsar i"),
    )
    minimal_activity = MassSpectrometry(
        id=ACTIVITY_IRI,
        carried_out_by=[INSTRUMENT_IRI],
        evaluated_entity=_sample_ref(),
    )
    minimal_dataset = MSDataset(
        id=DATASET_IRI,
        title=["Minimal legacy dataset"],
        description=["Minimal legacy test dataset."],
        conforms_to=[
            Standard(
                title="MS DCAT-AP Profile",
                description="https://w3id.org/NFDI4Chem/ms-dcat-ap",
            )
        ],
        was_generated_by=[ACTIVITY_IRI],
        is_about_entity=[_sample_ref()],
    )

    assert minimal_dataset.id == DATASET_IRI
    assert minimal_dataset.conforms_to is not None
    assert len(minimal_dataset.conforms_to) == 1
    assert minimal_dataset.conforms_to[0].title == "MS DCAT-AP Profile"
    assert len(minimal_dataset.was_generated_by) == 1
    assert minimal_activity.acquisition_mode is None
    assert minimal_activity.scan_polarity is None
    assert minimal_activity.scan_window_lower_limit is None
    assert minimal_instrument.mass_analyzer_type is None
    assert minimal_instrument.ionization_type is None


def test_missing_required_field_raises() -> None:
    """Omitting a required field must raise a validation error."""
    from pydantic import ValidationError

    with pytest.raises(ValidationError):
        MSDataset(  # type: ignore[call-arg]
            id=DATASET_IRI,
            title=["x"],
            description=["y"],
            # was_generated_by missing on purpose
            is_about_entity=[_sample_ref()],
        )


def test_michi_pydantic_model_validates_full_dataset() -> None:
    """The strict MIChI Pydantic model successfully validates a complete dataset."""
    from ms_dcat_ap.datamodel.ms_dcat_ap_michi_pydantic import (
        AcquisitionMode as MichiAcquisitionMode,
        DetectorType as MichiDetectorType,
        IonizationType as MichiIonizationType,
        Manufacturer as MichiManufacturer,
        MassAnalyzerType as MichiMassAnalyzerType,
        MassSpectrometer as MichiMassSpectrometer,
        MassSpectrometry as MichiMassSpectrometry,
        Model as MichiModel,
        MSDataset as MichiMSDataset,
        ScanPolarity as MichiScanPolarity,
        ScanPolarityEnum as MichiScanPolarityEnum,
        ScanWindowLowerLimit as MichiScanWindowLowerLimit,
        ScanWindowUpperLimit as MichiScanWindowUpperLimit,
        Standard as MichiStandard,
    )

    instrument = MichiMassSpectrometer(
        id=INSTRUMENT_IRI,
        manufacturer=MichiManufacturer(value="Thermo Fisher Scientific"),
        model=MichiModel(value="Q Exactive"),
        mass_analyzer_type=MichiMassAnalyzerType(value="orbitrap"),
        ionization_type=MichiIonizationType(value="electrospray ionization"),
        detector_type=MichiDetectorType(value="inductive detector"),
    )
    activity = MichiMassSpectrometry(
        id=ACTIVITY_IRI,
        carried_out_by=[INSTRUMENT_IRI],
        evaluated_entity=_sample_ref(),
        acquisition_mode=MichiAcquisitionMode(value="DDA"),
        scan_polarity=MichiScanPolarity(value=MichiScanPolarityEnum.positive_scan),
        scan_window_lower_limit=MichiScanWindowLowerLimit(
            value=100.0,
            has_quantity_type="qudt:DimensionlessRatio",
            unit="unit:NUM",
        ),
        scan_window_upper_limit=MichiScanWindowUpperLimit(
            value=1500.0,
            has_quantity_type="qudt:DimensionlessRatio",
            unit="unit:NUM",
        ),
    )
    ds = MichiMSDataset(
        id=DATASET_IRI,
        title=["MS measurement of a 10 uM caffeine standard solution"],
        description=["MIChI dataset description."],
        conforms_to=[
            MichiStandard(
                title="MIChI MS Profile",
                description="https://w3id.org/NFDI4Chem/ms-dcat-ap/profiles/michi",
            )
        ],
        was_generated_by=[ACTIVITY_IRI],
        is_about_entity=[_sample_ref()],
    )

    assert ds.id == DATASET_IRI
    assert len(ds.was_generated_by) == 1
    assert instrument.id == INSTRUMENT_IRI
    assert activity.id == ACTIVITY_IRI


def test_michi_pydantic_model_rejects_missing_recommended_fields() -> None:
    """The strict MIChI model rejects datasets missing MIChI required fields."""
    from pydantic import ValidationError
    from ms_dcat_ap.datamodel.ms_dcat_ap_michi_pydantic import (
        MassSpectrometer as MichiMassSpectrometer,
        MassSpectrometry as MichiMassSpectrometry,
        Model as MichiModel,
    )

    # In MIChI, manufacturer, mass_analyzer_type, ionization_type are required on MassSpectrometer
    with pytest.raises(ValidationError):
        MichiMassSpectrometer(
            id=INSTRUMENT_IRI,
            model=MichiModel(value="API QSTAR Pulsar i"),
        )

    # In MIChI, acquisition_mode, scan_polarity, scan limits are required on MassSpectrometry
    with pytest.raises(ValidationError):
        MichiMassSpectrometry(
            id=ACTIVITY_IRI,
            evaluated_entity=_sample_ref(),
        )


def test_yaml_example_dataset_against_both_models() -> None:
    """Test loading the Rutin YAML example dataset against base and MIChI models."""
    import yaml
    from ms_dcat_ap.datamodel.ms_dcat_ap_legacy_pydantic import (
        MSDataset as BaseDataset,
    )
    from ms_dcat_ap.datamodel.ms_dcat_ap_michi_pydantic import (
        MSDataset as MichiDataset,
    )
    from tests.profiles import LEGACY_PROFILE

    with open(LEGACY_PROFILE.valid_dir / "MSDataset-001.yaml") as f:
        data_full = yaml.safe_load(f)

    # Rutin dataset parses successfully with BOTH models
    assert BaseDataset(**data_full).id == data_full["id"]
    assert MichiDataset(**data_full).id == data_full["id"]

