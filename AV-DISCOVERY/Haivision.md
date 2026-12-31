# Haivision

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Makito X / X4 / FX encoder and decoder

- PEN: 25433
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.25433.2.1.1.1.1.2.0
- Serial OID: 1.3.6.1.4.1.25433.2.1.1.1.1.3.0
- Firmware OID: not published in the sources checked
- MAC OID: System type 1.3.6.1.4.1.25433.2.1.1.1.1.1.0; stream table discovery 1.3.6.1.4.1.25433.1.1.1.1.3.1.2.
- Other useful OIDs: MIB-II and SNMPv3 are listed by Haivision.
- SNMP versions: Haivision docs say proprietary MIBs HAI-VISION-MIB, HAI-AVT-STREAM-MIB, and HAI-HDC-MIB can be copied from the unit at /usr/share/snmp/mibs/HAI-*.txt. No public download of those files was found.
- Notes: https://doc.haivision.com/MakitoXEnc/2.5.2/supported-mibs
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
