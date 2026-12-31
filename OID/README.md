# OID Index

This folder contains per-manufacturer lists of SNMP Object Identifiers (OIDs)
extracted from every `.mib` file in this repository, plus web-documented OIDs
harvested from public monitoring templates and vendor documentation.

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
| `kind` | Node kind (`scalar`, `column`, `table`, `row`, `notification`, `node`, `compliance`, `group`, `enterprise-root`, `web-documented`, …) |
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
4. Web-documented OIDs from public sources (LibreNMS, Zabbix, Prometheus
   snmp_exporter, Checkmk, oidref.com, and vendor SNMP guides) were merged into
   the same manufacturer files. These rows use `kind=web-documented` and
   `module=web:<source>`. If a numeric OID was already present for that
   manufacturer from a MIB module, the MIB-sourced row was kept and the
   redundant web-documented row was omitted.

## IANA Private Enterprise Numbers

`IANA-ENTERPRISE-NUMBERS.csv` is the master registry with header:

```
oid,pen,organization
```

Each `oid` is `1.3.6.1.4.1.<PEN>`. Matching enterprise roots are also copied
into the corresponding manufacturer `OIDS.csv` files.

## Coverage

- Manufacturers covered: **1436**
- OID rows written (including enterprise roots): **3012919**
- Unique numeric OIDs: **2737945**
- MIB files processed: **22409**
- IANA PEN records: **68250**
- Web-documented OID rows (`kind=web-documented`): **15235**

## Top manufacturers by OID count

| Rank | Manufacturer | OID rows |
| ---: | --- | ---: |
| 1 | [Crystal Vision](C/Crystal Vision/) | 323961 |
| 2 | [Cisco](C/Cisco/) | 200604 |
| 3 | [HP](H/HP/) | 116853 |
| 4 | [D-Link](D/D-Link/) | 112070 |
| 5 | [Huawei](H/Huawei/) | 111325 |
| 6 | [Nortel](N/Nortel/) | 103480 |
| 7 | [IETF](I/IETF/) | 100070 |
| 8 | [Alcatel](A/Alcatel/) | 93504 |
| 9 | [Metaswitch](M/Metaswitch/) | 91994 |
| 10 | [LANCOM](L/LANCOM/) | 54590 |
| 11 | [H3C](H/H3C/) | 51824 |
| 12 | [IBM](I/IBM/) | 49162 |
| 13 | [ZyXEL](Z/ZyXEL/) | 37165 |
| 14 | [ALAXALA Networks](A/ALAXALA Networks/) | 32282 |
| 15 | [ADVA](A/ADVA/) | 30981 |
| 16 | [Juniper](J/Juniper/) | 29958 |
| 17 | [Nokia](N/Nokia/) | 29804 |
| 18 | [ICR-OS](I/ICR-OS/) | 28005 |
| 19 | [DASAN](D/DASAN/) | 27984 |
| 20 | [EnGenius](E/EnGenius/) | 27301 |
| 21 | [Edgecore](E/Edgecore/) | 26204 |
| 22 | [Teldat](T/Teldat/) | 24211 |
| 23 | [UNIS](U/UNIS/) | 23306 |
| 24 | [Fujitsu](F/Fujitsu/) | 18954 |
| 25 | [DPS Telecom](D/DPS Telecom/) | 18641 |
