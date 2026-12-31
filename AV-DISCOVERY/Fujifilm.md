# Fujifilm

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## FP-Z series projectors

- PEN: 28708
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: FP-Z6000 / FP-Z8000 documentation covers PJLink Class 1 and Class 2 on UDP 4352, including serial number and software version queries. The FUJIFILM Projector Management Tool manual says control uses PJLink commands. No SNMP agent or MIB was documented in those sources.
- Source: https://optics.fujifilm.com/projector/en/spec/manual/fp-z6000/technical_notes/pjlink/
- Source: https://asset.fujifilm.com/www/am/files/2026-04/2b6467ad1af4122094df233619a3104b/z-pjm_manual.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
