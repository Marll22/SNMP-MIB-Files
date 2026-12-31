# Ateme

SNMP identification notes for ServiceNow Discovery. Values below are taken from the repository MIB files.

## TITAN and TITAN Edge

- PEN: 27338
- sysObjectID: not separately published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: `productName` `1.3.6.1.4.1.27338.40.2` in the stored `TITAN-MIB`. The object description is `Titan Live 4.0`.
- Serial OID: not defined in `TITAN-MIB`
- Firmware OID: not defined in `TITAN-MIB`. `mibVersion` `1.3.6.1.4.1.27338.40.1` is the MIB version.
- MAC OID: not defined in `TITAN-MIB`
- Other useful OIDs: `titan` `1.3.6.1.4.1.27338.40`; alarm notification `1.3.6.1.4.1.27338.40.5.3`. The repository already contains `A/Ateme/TITAN-MIB.mib` and `A/Ateme/ATEME-TITAN-EDGE-MIB.mib`. Those objects are indexed in `OID/A/Ateme/OIDS.csv`.
- SNMP versions: the TITAN Live user manual version 4.1 describes SNMP communities and traps. The fetched alarm section does not name the SNMP version.
- Notes: The TITAN Live user manual version 4.1 says the default read-only community is `public` and the default read/write community is `private`. Traps can be sent to up to four receivers. smilint reports missing INET-ADDRESS-MIB and identifier-length warnings on the Edge MIB. The extractor still resolved the objects. Do not use TITAN subtree `27338.40` for a Kyrion DR5000 or CM5000.
- Source: repository files `A/Ateme/*.mib`
- Source: https://pdfcoffee.com/titan-live-um-v41pdf-pdf-free.html
- Source: https://docs.dataminer.services/connector/doc/Ateme_Titan_Live_Technical.html
- Notes: The TITAN Edge Gateway datasheet lists SNMP MIB v2c for alarms and traps. It does not print community strings. The stored Edge MIB places `titanEdge` at `1.3.6.1.4.1.27338.50`. A search of that stored module did not find a serial scalar. Do not use TITAN Live `productName` for TITAN Edge.
- Source: https://www.ateme.com/wp-content/uploads/2023/02/ateme-datasheet-titan-edge-gw-2025.pdf

## Kyrion DR5000

- PEN: 27338
- sysObjectID: the DR5000 user manual identification example returns `1.3.6.1.4.1.27338.5.2.2`. That node is `dr5000UnitModel`, and a GET of instance `.0` returns the string `DR5000`.
- Model OID: `dr5000UnitModel` `1.3.6.1.4.1.27338.5.2.2`
- Serial OID: `dr5000UnitSerialNumber` `1.3.6.1.4.1.27338.5.2.3`. snmptranslate resolved that object from the committed MIB.
- Firmware OID: `dr5000SoftwareCurrentVersion` `1.3.6.1.4.1.27338.5.6.1`. Backup is `.5.6.2` and factory is `.5.6.3`.
- SNMP versions: SNMPv2c. The agent listens on port 161, which the manual says is not configurable.
- Notes: The manual says the default SNMP passwords are `public` for the read community and `private` for the write community. Community changes require a reboot. The datasheet says the MIB downloads from the web GUI. The Observium issue OBS-3842 attachment `ATEME-DR5000-MIB.smi` passed `smilint -l 3`, compiled with mibdump, and snmptranslate resolved the identity objects. That module is stored as `A/Ateme/ATEME-DR5000-MIB.mib`. smilint level 6 reports identifier-length warnings and a missing revision for the last update. Do not use TITAN OIDs under `1.3.6.1.4.1.27338.40` for a DR5000.
- Source: https://cdn4.guidessimo.com/view/1897/1897381-kyrion_dr5000.pdf
- Source: https://www.easymanua.ls/ateme/kyrion-dr5000/manual?p=108
- Source: https://www.tonercable.com/pdf/Ateme_kyrion_DR5000_Reciever_Decoder.pdf

## Kyrion CM5000

- PEN: 27338
- sysObjectID: not printed in the checked CM5000 manual pages
- Model OID: `kyrion2Unit` is `1.3.6.1.4.1.27338.4.2`. The manual names `kyrion2UnitSerialNumber` and `kyrion2UnitName` and does not print their numeric leaves.
- Serial OID: named `kyrion2UnitSerialNumber`. Numeric leaf not printed.
- Firmware OID: `kyrion2Software` is `1.3.6.1.4.1.27338.4.4`. The manual says that node holds current and backup firmware. A firmware leaf OID was not printed.
- SNMP versions: the manual MIB guide uses SNMPv2c examples.
- Notes: The CM5000 user manual UM-CM5000-FW3.5.2.0-REV0.0 says community `public` is associated with read-only variables and `private` with read-write variables. Those strings can be overridden. No public CM5000 MIB file was retrieved. Do not apply DR5000 leaf OIDs to a CM5000.
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=81
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=82
- Source: https://www.manualslib.com/manual/2034207/Ateme-Kyrion-Cm5000.html?page=86

## ServiceNow use

Use `productName` `1.3.6.1.4.1.27338.40.2` after a walk confirms TITAN Live answers on PEN 27338. Use the DR5000 and CM5000 objects only for those Kyrion products.
