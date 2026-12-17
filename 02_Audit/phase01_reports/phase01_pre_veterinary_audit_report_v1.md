# Phase 01 — Pre-Veterinary Audit Report

Status: Veterinary review pending.

## Dataset Summary

| Stage | Images |
|---|---:|
| Original dataset | 2498 |
| Reconciled dataset | 2103 |
| Proposed quality exclusions | 792 |
| Proposed duplicate exclusions | 280 |
| Provisional clean dataset | 1031 |
| Primary analysis candidates | 1028 |
| Pending species review | 3 |
| Similarity families | 1008 |

## Primary Class Distribution

| Class | Images |
|---|---:|
| Healthy | 649 |
| LSD | 379 |
| Total | 1028 |

## Pending Species Review

- V0462
- V0854
- V0948

## Blinded Veterinary Review

- Reviewer packet records: 1031
- Blind ID mapping: verified
- Additional verified fields: relative_path, study_class, file_sha256
- Review rows started: 0
- Rows with all review fields populated: 0

## Family Linkage

- Similarity families: 1008
- Mixed-label families: ['F0193']

Mixed-label families must remain together during grouped splitting.

## Integrity

Checkpoint SHA-256: 456e0df7f4a31f657cdb6d6bc6bc9d8b8647cc02ad2b30fd2636ecfc86cfbd10

Clean manifest SHA-256: 9ef6c27c8fcfa85a897fcb5f097fe442154e74d962dda4708500afb2ead4d130

## Limitations

- Disease labels remain source-provided.
- AI-assisted visual screening is not veterinary validation.
- Pending species cases are excluded from primary candidates.
- Animal-level independence cannot be established.
- Final dataset approval remains pending.
