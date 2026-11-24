# final-project

Programming I (21960), UPF. Final Project.

## Group members

| GitHub username | Full name |
|---|---|
| BleichKylian | Kylian Bleich |
| calvin1896 | Calvin Cattau |
| livmagaard-oss | Liv Magård |
| hmoritz04 | Hendrik Moritz |

## Part 2 – Data-Driven Analysis

### Datasets

| Save to | City | Release (scrape date) | Download link |
|---|---|---|---|
| `data/athens_2025-12/listings.csv.gz` | Athens, Attica, Greece | 29 Dec 2025 | https://data.insideairbnb.com/greece/attica/athens/2025-12-28/data/listings.csv.gz |
| `data/athens_2026-09/listings.csv.gz` | Athens, Attica, Greece | 23 Sep 2026 | https://data.insideairbnb.com/greece/attica/athens/2026-09-22/data/listings.csv.gz |

Both are the detailed `listings.csv.gz` files. The September 2026 release is from the last 12 months; the December 2025 release is an earlier release of the same city. Data files are not committed (see `.gitignore`).

*Place `listings.csv.gz` from 29 Dec 2025 in `athens_2025-12` and `listings.csv.gz` from 23 Sep 2026 in `athens_2026-09`*

### Part 2 – Licence classification sources

Each Athens listing shows one legal ID in the `license` column. We classify it by the format of the number, as defined by the Greek tax authority (AADE):

| Type | Format | Meaning |
|---|---|---|
| AMA | 11 digits | Short-term rental registry number, stopped by the freeze in Municipal Districts 1–3 |
| MAG | 7 digits | Tourism-business notification number (replaces the ESL) |
| ESL | 16 characters, Greek letter in 5th place | Tourism-business special operating licence (MHTE) |

Tourism businesses with an ESL do not receive an AMA. Listings with no licence or "Exempt" are kept as separate groups.

Sources:
- AADE, *Listings – Avoid Mistakes* (number formats): https://aade.gr/sites/default/files/2022-07/Listings_Avoid%20Mistakes.pdf
- AADE, *Short-term rental via digital platforms – core obligations* (tourism businesses get no AMA): https://aade.gr/sites/default/files/2022-07/STR%20via%20DG_CORE%20OBLIGATIONS.pdf
- Freeze: Art. 111 para. 2A of Ν. 4446/2016, added by Art. 29 of Ν. 5162/2024 (ΦΕΚ Α' 198/05.12.2024), as amended. No first-time registration in the short-term rental registry (no new AMA) for properties in Municipal Districts 1–3 of Athens.
  - Law text (ΦΕΚ, hosted by AADE): https://aade.gr/sites/default/files/2025-01/198_5162.pdf
  - Consolidated Art. 111 (AADE, Feb 2025): https://aade.gr/sites/default/files/2025-02/aade_arthro_111_kwdikop_18_2v1.pdf
  - Extended to 31 Dec 2026 by ministerial decision ΚΥΑ 225563 ΕΞ 2025 (ΦΕΚ Β' 7200/2025)
  - Amended again by Art. 5 of Ν. 5313/2026 (ΦΕΚ Α' 102/25.06.2026)
  - Both Inside Airbnb releases (29 Dec 2025 and 24 Sep 2026) fall inside the freeze.
