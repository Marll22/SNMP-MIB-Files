# OID Index

This folder contains per-manufacturer lists of SNMP Object Identifiers (OIDs)
extracted from every `.mib` file in this repository.

## Folder structure

The layout mirrors the repository root:

```
OID/
  IANA-ENTERPRISE-NUMBERS.csv
  README.md
  <Letter>/
    <Manufacturer>/
      OIDS.csv
```

Letters are `#` for names that start with a digit, otherwise `A`–`Z`.
Manufacturer folder names are canonical and properly capitalized.
Obvious casing and alias duplicates from the MIB tree are merged into one folder.

## CSV schema

Each `OIDS.csv` (or `OIDS-PART-N.csv` when a vendor exceeds 25 MB) has the header:

```
oid,name,module,kind,syntax,access
```

| Column | Meaning |
| --- | --- |
| `oid` | Numeric object identifier |
| `name` | Descriptor / symbol name |
| `module` | MIB module that defines the object |
| `kind` | Node kind (`scalar`, `column`, `table`, `row`, `notification`, `node`, `compliance`, `group`, `enterprise-root`, …) |
| `syntax` | SMI syntax or type when known |
| `access` | MAX-ACCESS / ACCESS when known |

Rows are deduplicated on `(oid, name, module)` and sorted by numeric OID.

## Extraction method

1. `smidump -f python` (libsmi / smitools) was run on every `.mib` file.
   A full-repo `SMIPATH` and module-name symlink farm were used so cross-module
   `IMPORTS` resolve, with IETF, IANA, and IEEE modules preferred.
2. A Python ASN.1/SMI parent-child resolver walked every MIB definition and
   filled OIDs that `smidump` could not fully parse, seeded with the standard
   roots (`iso`, `org`, `dod`, `internet`, `mgmt`, `mib-2`, `experimental`,
   `private`, `enterprises`, `snmpV2`) plus symbols resolved by `smidump`.
3. Official IANA Private Enterprise Numbers were attached as `enterprise-root`
   rows (`module=IANA-ENTERPRISE-NUMBERS`) for each manufacturer.

## IANA Private Enterprise Numbers

`IANA-ENTERPRISE-NUMBERS.csv` is the master registry with header:

```
oid,pen,organization
```

Each `oid` is `1.3.6.1.4.1.<PEN>`. Matching enterprise roots are also copied
into the corresponding manufacturer `OIDS.csv` files.

## Coverage

- Manufacturers covered: **1063**
- OID rows written (including enterprise roots): **2001175**
- Unique numeric OIDs: **1790993**
- MIB files processed: **14977**
- IANA PEN records: **68250**

## Top manufacturers by OID count

| Rank | Manufacturer | OID rows |
| ---: | --- | ---: |
| 1 | [Cisco](C/Cisco/) | 195053 |
| 2 | [HP](H/HP/) | 114361 |
| 3 | [IETF](I/IETF/) | 98068 |
| 4 | [Alcatel](A/Alcatel/) | 80693 |
| 5 | [D-Link](D/D-Link/) | 79678 |
| 6 | [Huawei](H/Huawei/) | 67508 |
| 7 | [LANCOM](L/LANCOM/) | 51263 |
| 8 | [IBM](I/IBM/) | 46944 |
| 9 | [H3C](H/H3C/) | 43314 |
| 10 | [Nortel](N/Nortel/) | 39401 |
| 11 | [ZyXEL](Z/ZyXEL/) | 31605 |
| 12 | [Juniper](J/Juniper/) | 28480 |
| 13 | [ICR-OS](I/ICR-OS/) | 28005 |
| 14 | [DASAN](D/DASAN/) | 27984 |
| 15 | [Edgecore](E/Edgecore/) | 25870 |
| 16 | [ADVA](A/ADVA/) | 25625 |
| 17 | [Fujitsu](F/Fujitsu/) | 18792 |
| 18 | [DPS Telecom](D/DPS Telecom/) | 18641 |
| 19 | [Dell](D/Dell/) | 17372 |
| 20 | [EdgeCOS](E/EdgeCOS/) | 17354 |
| 21 | [3Com](#/3Com/) | 16919 |
| 22 | [ALAXALA Networks](A/ALAXALA Networks/) | 16792 |
| 23 | [Informant Systems](I/Informant Systems/) | 16443 |
| 24 | [Asentria](A/Asentria/) | 15670 |
| 25 | [Ciena](C/Ciena/) | 14949 |

