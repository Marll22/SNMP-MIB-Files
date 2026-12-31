# Atlona

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Atlona devices managed by Velocity Device Manager

- PEN: not recorded
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Velocity Device Manager release notes mention SNMP trap notifications. No Atlona PEN or public MIB was found in this pass.
- SNMP versions: not published in the sources checked
- Notes: Atlona support is the documented path for MIB files; none were downloaded.
- Source: https://ts.atlona.com/product/at-vdm-sw/

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
