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

## Kyrion DR5000

- PEN: 27338
- sysObjectID: the DR5000 user manual identification example returns `1.3.6.1.4.1.27338.5.2.2`. That node is `dr5000UnitModel`, and a GET of instance `.0` returns the string `DR5000`.
- Model OID: `dr5000UnitModel` `1.3.6.1.4.1.27338.5.2.2`
- Serial OID: the manual names `dr5000UnitSerialNumber` and shows a GET of instance `.0`, but it does not print the numeric leaf. Do not invent that number.
- Firmware OID: `dr5000Software` is `1.3.6.1.4.1.27338.5.6`. The manual says that node holds current, backup, and factory firmware information. It does not print a single firmware leaf OID.
- SNMP versions: SNMPv2c. The agent listens on port 161, which the manual says is not configurable.
- Notes: The manual says the default SNMP passwords are `public` for the read community and `private` for the write community. Community changes require a reboot. The datasheet says the MIB downloads from the web GUI. No public DR5000 MIB file was retrieved. Do not use TITAN OIDs under `1.3.6.1.4.1.27338.40` for a DR5000.
- Source: https://cdn4.guidessimo.com/view/1897/1897381-kyrion_dr5000.pdf
- Source: https://www.easymanua.ls/ateme/kyrion-dr5000/manual?p=108
- Source: https://www.tonercable.com/pdf/Ateme_kyrion_DR5000_Reciever_Decoder.pdf

## ServiceNow use

Use the indexed TITAN objects after a walk confirms the device answers on PEN 27338.
