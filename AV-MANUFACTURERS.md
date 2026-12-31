# AV and broadcast manufacturers

Summary of public SNMP MIBs, OID indexes, and ServiceNow Discovery identification data collected on branch `cursor/av-snmp-mibs-oids-ddaa` for pull request #15. Counts were taken after 2026-12-31 16:00 UTC. Pull request #14 head `db04b744` changes `OID/README.md`, so this file does not update that README.

## Totals

- New MIB files added by this branch: 323
- Manufacturer directories that received new MIB files: 60
- Of those, manufacturer directories that did not exist on `main`: 52
- OID index files added: 260
- OID index files modified: 40
- OID rows added across those indexes: 381623
- Identification rows in `AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv`: 2215
- Unique manufacturer names in that CSV: 1447
- Identification rows with a recorded sysObjectID value: 549
- Markdown files under `AV-DISCOVERY/`: 449
- Files under `AV-DISCOVERY/`: 450

## Manufacturers with new MIB files

| Manufacturer directory | New MIB files | New directory | OID rows added |
| --- | ---: | --- | ---: |
| Cross Technologies | 82 | yes | 1313 |
| Luxul | 63 | yes | 5899 |
| IRT Electronics | 49 | yes | 838 |
| Masterclock | 14 | yes | 352 |
| SMART Technologies | 10 | yes | 1386 |
| Nautel | 8 | yes | 4899 |
| AJA | 6 | yes | 91 |
| Itelco | 6 | yes | 8357 |
| Ross Video | 5 | no | 2503 |
| Artel | 4 | no | 1953 |
| AudioScience | 4 | yes | 129 |
| DekTec | 4 | yes | 153 |
| Junger Audio | 4 | yes | 294 |
| Panasonic | 3 | no | 105 |
| Tandberg Television | 3 | no | 136 |
| Terrasat | 3 | yes | 63 |
| Verint | 3 | yes | 50 |
| ATX Networks | 2 | yes | 146 |
| Avigilon | 2 | yes | 42 |
| Bird Technologies | 2 | yes | 65 |
| Harris | 2 | yes | 3711 |
| Infinet | 2 | no | 73 |
| Powersoft | 2 | yes | 132 |
| Printer Working Group | 2 | no | 200 |
| RACOM | 2 | yes | 265 |
| TASCAM | 2 | yes | 35 |
| Adder | 1 | yes | 52 |
| Afar Communications | 1 | yes | 31 |
| Altec AIR | 1 | yes | 104 |
| Antrica | 1 | yes | 37 |
| Arkona Technologies | 1 | yes | 36 |
| astrastudio | 1 | yes | 40 |
| Ateme | 1 | no | 2232 |
| AtlasIED | 1 | yes | 24 |
| Bose | 1 | yes | 216 |
| Broadcast Tools | 1 | yes | 95 |
| Btech | 1 | no | 97 |
| d&b audiotechnik | 1 | yes | 9 |
| DirectOut | 1 | yes | 196 |
| Elecard | 1 | yes | 19 |
| FOR-A | 1 | yes | 178 |
| Hanwha Vision | 1 | yes | 3500 |
| i-PRO | 1 | yes | 1017 |
| JBL | 1 | yes | 25 |
| Linear Acoustic | 1 | yes | 157 |
| Middle Atlantic | 1 | yes | 901 |
| Oncam | 1 | yes | 22 |
| Paradise Datacom | 1 | yes | 30 |
| PCS Electronics | 1 | yes | 31 |
| Peak Audio | 1 | yes | 164 |
| Pelco | 1 | yes | 72 |
| Planar | 1 | yes | 70 |
| QVidium | 1 | yes | 19 |
| Rane | 1 | yes | 22 |
| Sonifex | 1 | yes | 63 |
| Studio Technologies | 1 | yes | 148 |
| Telestream | 1 | yes | 204 |
| Thrane & Thrane | 1 | yes | 171 |
| USL | 1 | yes | 67 |
| ZeeVee | 1 | yes | 84 |

OID rows added counts net new data rows in `OID/<Letter>/<Manufacturer>/OIDS.csv` compared with `main`. A manufacturer can have OID rows without a new MIB file when the public MIB failed validation and the numeric objects were indexed as web-documented rows.

## ServiceNow discovery notes

Use `AV-DISCOVERY/AV-SNMP-IDENTIFICATION.csv` as the identification catalog. Each row records manufacturer, PEN, product family, sysObjectID, sysDescr pattern, model, serial, firmware, and MAC OIDs when a source published them, plus community and enablement notes. Empty cells mean the checked source did not publish that value.

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Confirm serial, model, and firmware instances with a walk before writing a custom pattern.

Community defaults differ by product family. Do not assume `public` when a source prints `private`, an empty string, no community, or SNMP disabled by default.

## Coordination with pull request #14

Pull request #14 (`cursor/add-qnap-public-mibs-25d4`) and this branch both change 49 paths relative to `main`. Twenty of those paths are identical on both branches. Twenty-nine paths differ, including several MIB files and OID indexes. This branch did not modify `OID/README.md`. Merging both pull requests into `main` will need a content merge for the differing paths.

## Validation

Committed MIB files were checked with `smilint -l 3`, pysmi or mibdump, and `snmptranslate` during the search. Modules that failed those checks, redefined standard identifiers, or carried a redistribution restriction were not committed as `.mib` files. Their numeric objects were indexed when the source printed them.
