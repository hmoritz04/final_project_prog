# final-project

Programming I (21960), UPF. Final Project.

## Group members

| GitHub username | Full name |
|---|---|
| BleichKylian | Kylian Bleich |
| calvin1896 | Calvin Cattau |
| livmagaard-oss | Liv Magård |
| hmoritz04 | Hendrik Moritz |

## Branches and pull requests
We decided to keep branch part1 and branch part2, so they remain visible in the Graph together with the pull requests

## Part 2 – Data-Driven Analysis

### Datasets

| Save to | City | Release (scrape date) | Download link |
|---|---|---|---|
| `data/athens_2025-12/listings.csv.gz` | Athens, Attica, Greece | 29 Dec 2025 | https://data.insideairbnb.com/greece/attica/athens/2025-12-28/data/listings.csv.gz |
| `data/athens_2026-09/listings.csv.gz` | Athens, Attica, Greece | 23 Sep 2026 | https://data.insideairbnb.com/greece/attica/athens/2026-09-22/data/listings.csv.gz |

Both are the detailed `listings.csv.gz` files. The September 2026 release is from the last 12 months; the December 2025 release is an earlier release of the same city. Data files are not committed (see `.gitignore`).

*Place `listings.csv.gz` from 29 Dec 2025 in `athens_2025-12` and `listings.csv.gz` from 23 Sep 2026 in `athens_2026-09`*

## Question

Since 1 January 2025, no new short-term-rental registration numbers (AMA) can be issued in Municipal Districts 1–3 of Athens. While the freeze is in force, how do the listings entering and leaving central Athens differ in licence type from the rest of the city?

## Verdict

New listings entered the freeze zone at the same rate as the rest of Athens. Fewer of them came in with an AMA than outside, but far more used a tourism-business licence (ESL), and 84% of those ESL listings belong to hosts with 6 or more listings. This suggests that professional hosts keep entering the centre through a licence the freeze does not cover.

**1. New listings kept entering the centre**
- Per 100 December listings, 15.4 new listings appeared in the freeze zone and 15.6 in the rest of Athens.
- Fewer listings left the zone (12.8 vs 15.4 per 100), so the zone grew more -> about +2.6 listings per 100 against +0.2 outside.

**2. Fewer came in with an AMA, far more with an ESL**
- New listings with an AMA were slightly less common in the zone (11.3 vs 13.7 per 100). The data cannot show whether these numbers were issued before the freeze or legally after it. 10% of them reuse a licence that already existed in December (8% outside), so relisting explains only a small part.
- New listings with an ESL (tourism-business licence, not covered by the freeze) were about seven times more common in the zone (2.9 vs 0.4 per 100): 18.6% of the zone's new listings against 2.7% outside.
- This shifted the whole market: in December both zones had the same ESL share among all listings (3.2% vs 3.3%). By September it had risen to 6.2% in the zone and fallen to 2.6% outside.

**3. The new ESL listings come mainly from professional hosts**
- 84% of the zone's new ESL listings belong to hosts with 6 or more listings, against 55% of its new AMA listings. Only 4 of the 259 come from single-listing hosts.

**4. Missing licences are not the way around the freeze**
- New listings without a licence were equally rare in both zones (0.6 vs 0.7 per 100).


### New listings classification

A listing is **new** if its `id` is in September but not in December. It **left** if its `id` is in December but not in September.
This does not need reviews, so no listing is dropped for having none.
We save the ids before removing hotel rooms, so a listing that only changed its room type is not counted as new.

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

### Host type

`calculated_host_listings_count` gives the number of listings the host has in Athens at the time of the scrape. We group hosts into single (1 listing), small (2–5) and professional (6+). The cut-offs are our choice: 6+ listings is more than a private person plausibly manages alongside their own home. Each row is a listing, so the shares describe listings, not hosts: a host with 30 listings counts 30 times.

**Limits:**
- **Zone:** Inside Airbnb neighbourhoods do not follow district borders, and Airbnb shifts listing locations by up to 150 m. Some neighbourhoods counted as "Rest of Athens" (e.g. Akropoli, Zappeio) are probably inside the frozen districts, which makes the two zones look more alike.
- **New by ID:** a listing hidden in December and active again in September counts as new, and one hidden in September counts as having left. December is low season and September high season, which makes this more likely, but both zones share the same dates.
- **Licence:** self-reported by hosts. An AMA does not show when it was issued, so new listings with an AMA in the zone may use pre-freeze numbers or legal new ones (change of owner or manager).
- **Snapshots:** listings created and removed between the two scrape dates are not seen. Both zones share these dates, so the licence mix is more reliable than the total number of new listings.
- **No pre-freeze release:** both releases come after 1 Jan 2025, so we compare zones, not before and after. Equal entry rates do not prove the freeze had no effect, because without it the centre might have grown faster.
- **Host type:** an ESL is a business licence, so its holders are likely to be larger hosts anyway.
- **Graph:** MAG is also a tourism-business licence, but it is shown separately in graph3 because only ESL rises in the zone.


### Limitations


### References

- iefimerida.gr (2024-09-09). *Οι περιοχές της Αθήνας που μπαίνει φρένο σε νέα Airbnb – Χάρτης* [transl.: The areas of Athens where new Airbnbs are being frozen – Map]. Used for: neighbourhoods per Municipal District. https://www.iefimerida.gr/ellada/oi-periohes-athinas-poy-mpainei-freno-se-nea-airbnb-hartis (accessed 2026-11-24)
- Independent Authority for Public Revenue (AADE) (2022-07). *Listings – Avoid Mistakes*. Used for: registry number (AMA) formats. https://aade.gr/sites/default/files/2022-07/Listings_Avoid%20Mistakes.pdf (accessed 2026-11-24)
- AADE (2022-07). *Short-term rental via digital platforms – core obligations*. Used for: tourism businesses receive no AMA. https://aade.gr/sites/default/files/2022-07/STR%20via%20DG_CORE%20OBLIGATIONS.pdf (accessed 2026-11-24)
- Greek Law 5162/2024, Art. 29 (Government Gazette A' 198, 2024-12-05), adding Art. 111 para. 2A to Law 4446/2016. https://aade.gr/sites/default/files/2025-01/198_5162.pdf
- AADE (2025-02). *Consolidated Art. 111 of Law 4446/2016*. https://aade.gr/sites/default/files/2025-02/aade_arthro_111_kwdikop_18_2v1.pdf
- Joint Ministerial Decision 225563 ΕΞ 2025 (Government Gazette B' 7200/2025), extending the freeze to 2026-12-31.
- Greek Law 5313/2026, Art. 5 (Government Gazette A' 102, 2026-06-25).
