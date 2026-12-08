# Assemble and verify the ion-family register

The input sources are ChEBI CORE OBO, release 258 (4 December 2026), and the NIST ASD ionization-energy table query for H–Og. The builder forces no catalog record into either of the UAD parent lineages. Aster and Birch are experimental names for two modeled source reservoirs and require actual provenance to assign a physical ion.

[ChEBI ontology download](https://purl.obolibrary.org/obo/chebi/chebi_core.obo.gz) · [ChEBI release archive](https://ftp.ebi.ac.uk/pub/databases/chebi/archive/) · [NIST query](https://physics.nist.gov/cgi-bin/ASD/ie.pl?spectra=H-Og&units=1&format=3&order=0&at_num_out=on&sp_name_out=on&ion_charge_out=on&e_out=0&unc_out=on&biblio=on) · [ASD citation](https://doi.org/10.18434/T4W30F)

From the repository root, supply the original compressed OBO at /tmp/chebi_core.obo.gz. Compare its SHA-256 with the published snapshot; an updated ontology can change the assignments. The NIST source TSV is included in compressed form, preserving its fields and references.

```sh
gzip -dc reproducibility/ion_registry/nist_asd_source.tsv.gz > /tmp/uad-nist-snapshot.tsv
python reproducibility/ion_registry/build.py /tmp/chebi_core.obo.gz /tmp/uad-nist-snapshot.tsv --out /tmp/uad-registry
python reproducibility/ion_registry/verify.py /tmp/uad-registry
```

The ChEBI parser excludes obsolete terms, follows transitive “is a” relationships from ion, cation, anion and zwitterion, and independently includes every entry with recorded nonzero formal charge. Clear single-element and fully parsable formulae, or explicit atomicity ancestry, distinguish monoatomic from polyatomic. A variable or unspecified atomicity with resolved charge is recorded separately. Explicit charge conflicting with class polarity and net-zero entries under an ion class are routed to review groups. Net-neutral zwitterions are flagged separately. Immediate source parents supply the named family memberships, and each membership points back to its original ChEBI accession. This is a reproducible classification rule applied to source annotations; lack of a classification cannot establish that an ion does not exist.

Rows for atomic spectroscopic stages have stable local keys of the form ASD:atomic-number:+charge. The element-specific family names combine the source's chemical symbol with “atomic cations.” Distinct spectral states, charge states and molecular isotopologues are not silently equated. The two sources retain independent identifiers even when they overlap.

**Attribution.** ChEBI is produced by EMBL-EBI and collaborators; release 258 declares [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Our changes select and group records and add the family and provenance fields. Atomic data are attributed to the National Institute of Standards and Technology Atomic Spectra Database. Original uncertainty indicators and references are retained in the included NIST source snapshot. [Chemical Entities of Biological Interest](https://www.ebi.ac.uk/chebi/) · [NIST database contents](https://www.nist.gov/pml/atomic-spectra-database-contents)
