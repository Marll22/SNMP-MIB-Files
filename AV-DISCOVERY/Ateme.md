# Ateme

SNMP identification notes for ServiceNow Discovery. Values below are taken from the repository MIB files.

## TITAN and TITAN Edge

- PEN: 27338
- sysObjectID: not separately published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: see `OID/A/Ateme/OIDS.csv`
- Serial OID: see the OID index
- Firmware OID: see the OID index
- MAC OID: see the OID index
- Other useful OIDs: the repository already contains `A/Ateme/TITAN-MIB.mib` and `A/Ateme/ATEME-TITAN-EDGE-MIB.mib`. Those objects are now indexed.
- SNMP versions: not re-checked in this pass
- Notes: smilint reports missing INET-ADDRESS-MIB and identifier-length warnings on the Edge MIB. The extractor still resolved the objects.
- Source: repository files `A/Ateme/*.mib`

## ServiceNow use

Use the indexed TITAN objects after a walk confirms the device answers on PEN 27338.
