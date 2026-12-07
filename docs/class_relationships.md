# Mass spectrometry class relationships

The four DCAT-AP+ provenance classes form the center of the diagram. ChemDCAT-AP and MS DCAT-AP specialize that core. Solid arrows represent slots, and dashed arrows represent LinkML inheritance or a mixin.

```mermaid
flowchart TB
    subgraph MS["MS DCAT-AP"]
        MSDataset
        MassSpectrometry
        MassSpectrometer
        MSSample
        SubstanceMSSample
        MaterialMSSample
    end

    subgraph CHEM["ChemDCAT-AP"]
        MaterialSample
        SubstanceSample
        ChemicalEntity
    end

    subgraph CORE["DCAT-AP+ provenance core"]
        Dataset["Dataset (dcat:Dataset)"]
        DataGeneratingActivity["DataGeneratingActivity (prov:Activity)"]
        EvaluatedEntity["EvaluatedEntity (prov:Entity)"]
        EvaluatedActivity["EvaluatedActivity (prov:Activity)"]

        Dataset -->|"was_generated_by (prov:wasGeneratedBy) · required"| DataGeneratingActivity
        Dataset -->|"is_about_entity (dcterms:subject)"| EvaluatedEntity
        Dataset -->|"is_about_activity (dcterms:subject)"| EvaluatedActivity
        DataGeneratingActivity -->|"evaluated_entity (prov:used)"| EvaluatedEntity
        DataGeneratingActivity -->|"evaluated_activity (prov:wasInformedBy)"| EvaluatedActivity
    end

    Device["Device · DCAT-AP+"]
    Entity["Entity · DCAT-AP+"]

    MSDataset -. is_a .-> Dataset
    MassSpectrometry -. is_a .-> DataGeneratingActivity
    MassSpectrometer -. is_a .-> Device
    MSSample -. is_a .-> MaterialSample
    MaterialMSSample -. is_a .-> MSSample
    SubstanceMSSample -. is_a .-> MSSample
    SubstanceMSSample -. mixin .-> SubstanceSample
    SubstanceSample -. is_a .-> MaterialSample
    MaterialSample -. is_a .-> EvaluatedEntity
    EvaluatedEntity -. is_a .-> Entity
    ChemicalEntity -. is_a .-> Entity

    MSDataset -->|"was_generated_by · 1..n"| MassSpectrometry
    MSDataset -->|"is_about_entity · recommended · 0..n"| MaterialSample
    MassSpectrometry -->|"evaluated_entity · 1"| MaterialSample
    MassSpectrometry -->|"carried_out_by · legacy 0..1 / MIChI 1"| MassSpectrometer
    SubstanceMSSample -->|"composed_of · 1..n"| ChemicalEntity

    classDef ms fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef chem fill:#dcfce7,stroke:#15803d,color:#14532d
    classDef dcat fill:#f3e8ff,stroke:#7e22ce,color:#3b0764
    classDef dataset fill:#fff2cc,stroke:#d6b656,color:#3f3005
    classDef activity fill:#dae8fc,stroke:#6c8ebf,color:#172554
    classDef entity fill:#f8cecc,stroke:#b85450,color:#4a1614
    style CORE fill:#f8fafc,stroke:#475569,stroke-width:2px
    class MSDataset,MassSpectrometry,MassSpectrometer,MSSample,SubstanceMSSample,MaterialMSSample ms
    class MaterialSample,SubstanceSample,ChemicalEntity chem
    class Device,Entity dcat
    class Dataset dataset
    class DataGeneratingActivity,EvaluatedActivity activity
    class EvaluatedEntity entity
```

[Download the SVG for presentations](class_relationships.svg)
