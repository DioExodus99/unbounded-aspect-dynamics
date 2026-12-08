# The UAD ion-family register

**27,013 source records have designations, with 4,015 named chemical or spectroscopic groupings.** Download the register, unzip it, and open **ion-assignments.tsv** in a spreadsheet. Each row gives the source identifier, the species or class name, its broad designation and its named family memberships. Individual ChEBI entries can belong to more than one published chemical class. The accompanying named-families.tsv makes every grouping and membership count searchable.

[Download the complete register](ion-family-register.zip) · [Browse the named family index](families.tsv) · [Broad designation counts](designations.tsv) · [Numbered research results](../../notes/ION_ROUTES_7056_10055.md)

## The two source families

| UAD family name | What it designates |
|---|---|
| **Aster** | Modeled parent population A. It supplies the detached members in A trials. |
| **Birch** | Modeled parent population B. It supplies the detached members in B trials. |

Their origin labels persist when their compositions change. In the 80% versus 20% sodium example, four readings from a modeled pump probe distinguished Aster from Birch with 83.24% accuracy. With equal composition, the same four readings achieved 50%. No catalog ion has been observed to descend from either modeled parent. Every chemical-record parent-cluster field is therefore **unassigned**. [Family tests and geometry](../ion_routes/ion_families.tsv)

## Named chemical families in the register

| Example | Broad designation | Examples of its ChEBI family names |
|---|---|---|
| Na⁺, CHEBI:29101 | Atomic cation | Alkali metal cation, monoatomic monocation, elemental sodium |
| K⁺, CHEBI:29103 | Atomic cation | Alkali metal cation, monoatomic monocation, elemental potassium |
| Ca²⁺, CHEBI:29108 | Atomic cation | Calcium cation, divalent metal cation, monoatomic dication |
| Cl⁻, CHEBI:17996 | Atomic anion | Halide anion, monoatomic chlorine |

Sodium and potassium illustrate how two ions can share an established family and still be distinguished by a selective protein. Membership in a chemical class does not by itself identify a historical parent.

## Coverage and interpretation

- **ChEBI release 258.** The build read 219,228 non-obsolete uniquely identified OBO terms and selected 21,102 charge-, ion-class- or zwitterion-related records. The named memberships are the published direct “is a” classes, with source identifiers retained. Some records denote broad classes. Neutral zwitterions have their own designation. A further 812 net-zero records classified under ion branches and 31 conflicts are flagged for review and kept visible. The family index counts a membership in each applicable group. [ChEBI data and definitions](https://www.ebi.ac.uk/chebi/downloads)
- **NIST Atomic Spectra Database.** The H–Og ionization-energy query returned 5,911 positively charged atomic stages, spanning 109 atomic numbers. Each stage is placed in an element-specific atomic-cation family. We exclude 108 neutral rows. The registry preserves the source's ionization-energy notation, including bracketed, parenthesized and missing values. Database inclusion alone does not imply that each state was directly observed. [NIST ASD](https://doi.org/10.18434/T4W30F)
- **Counting.** The 27,013 rows are source records, not a deduplicated count of distinct ions in nature. A species such as Na⁺ can have a ChEBI entry and a NIST spectroscopic entry. Isotope, molecular structure, charge, protonation, experimental conditions and source lineage can distinguish different kinds of records. Neither database covers every ion ever studied or identifies the origin of a given particle. [Rebuild procedure and precise inclusion rules](../../reproducibility/ion_registry/README.md)

The ZIP collects all assignments into one spreadsheet-readable file. Smaller compressed tables and their identifier ranges are listed individually in [parts.tsv](parts.tsv). [Source fingerprints](snapshot.json) · [Output checksums](SHA256SUMS)
