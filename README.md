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


### New listings classification

We do not know when a listing was created, so we use its first review as a proxy. A listing counts as new if its first review is after the December scrape (29 Dec 2025). Listings with no review yet cannot be dated and are left out, so this undercounts the newest listings in both zones alike.

### Matching neighbourhood

The freeze applies to Municipal Districts 1–3 of Athens, but each listing only shows its Inside Airbnb neighbourhood in the `neighbourhood_cleansed` column. We count a neighbourhood as inside the freeze zone only if the source below names it:

| Municipal District | Named in source | `neighbourhood_cleansed` |
|---|---|---|
| 1st | Πλάκα, Σύνταγμα, Μοναστηράκι | ΕΜΠΟΡΙΚΟ ΤΡΙΓΩΝΟ-ΠΛΑΚΑ |
| 1st | Κουκάκι | ΚΟΥΚΑΚΙ-ΜΑΚΡΥΓΙΑΝΝΗ |
| 1st | Κολωνάκι | ΚΟΛΩΝΑΚΙ |
| 1st | Ιλίσια | ΙΛΙΣΙΑ |
| 1st | Εξάρχεια, Νεάπολη | ΜΟΥΣΕΙΟ-ΕΞΑΡΧΕΙΑ-ΝΕΑΠΟΛΗ |
| 2nd | Νέος Κόσμος | ΝΕΟΣ ΚΟΣΜΟΣ |
| 2nd | Παγκράτι | ΠΑΓΚΡΑΤΙ |
| 3rd | Θησείο | ΘΗΣΕΙΟ |
| 3rd | Πετράλωνα | ΠΕΤΡΑΛΩΝΑ |
| 3rd | Γκάζι | ΓΚΑΖΙ |
| 3rd | Βοτανικός | ΒΟΤΑΝΙΚΟΣ |
| 3rd | Ρουφ | ΡΟΥΦ |

Ομόνοια, Μετς, Άγιος Αρτέμιος and Μεταξουργείο are also named in the source but have no matching Inside Airbnb neighbourhood. All other neighbourhoods are kept as the non-freeze group, so the freeze-zone group is a conservative subset of the legal zone.

### Matching license

Each Athens listing shows one legal ID in the `license` column. We classify it by the format of the number, as defined by the Greek tax authority (AADE):

| Type | Format | Meaning |
|---|---|---|
| AMA | 11 digits | Short-term rental registry number, stopped by the freeze in Municipal Districts 1–3 |
| MAG | 7 digits | Tourism-business notification number (replaces the ESL) |
| ESL | 16 characters, Greek letter in 5th place | Tourism-business special operating licence (MHTE) |

Tourism businesses with an ESL do not receive an AMA. Listings with no licence or "Exempt" are kept as separate groups.


### References

- iefimerida.gr (2024-09-09). *Οι περιοχές της Αθήνας που μπαίνει φρένο σε νέα Airbnb – Χάρτης* [transl.: The areas of Athens where new Airbnbs are being frozen – Map]. Used for: neighbourhoods per Municipal District. https://www.iefimerida.gr/ellada/oi-periohes-athinas-poy-mpainei-freno-se-nea-airbnb-hartis (accessed 2026-11-24)
- Independent Authority for Public Revenue (AADE) (2022-07). *Listings – Avoid Mistakes*. Used for: registry number (AMA) formats. https://aade.gr/sites/default/files/2022-07/Listings_Avoid%20Mistakes.pdf (accessed 2026-11-24)
- AADE (2022-07). *Short-term rental via digital platforms – core obligations*. Used for: tourism businesses receive no AMA. https://aade.gr/sites/default/files/2022-07/STR%20via%20DG_CORE%20OBLIGATIONS.pdf (accessed 2026-11-24)
- Greek Law 5162/2024, Art. 29 (Government Gazette A' 198, 2024-12-05), adding Art. 111 para. 2A to Law 4446/2016. https://aade.gr/sites/default/files/2025-01/198_5162.pdf
- AADE (2025-02). *Consolidated Art. 111 of Law 4446/2016*. https://aade.gr/sites/default/files/2025-02/aade_arthro_111_kwdikop_18_2v1.pdf
- Joint Ministerial Decision 225563 ΕΞ 2025 (Government Gazette B' 7200/2025), extending the freeze to 2026-12-31. VERIFY: URL
- Greek Law 5313/2026, Art. 5 (Government Gazette A' 102, 2026-06-25). VERIFY: URL
