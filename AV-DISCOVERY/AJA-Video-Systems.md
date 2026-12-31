# AJA Video Systems

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## FS1 / FS1-X / FS2 / FS4 / FS-HDR

- PEN: 30641
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Product MIB roots: FS1 1.3.6.1.4.1.30641.10, FS2 .30, FS1-X .40, FS4 .60, FS-HDR .70. Alarm objects are defined in the product MIBs.
- SNMP versions: not published in the sources checked
- Notes: SNMP is documented on FS2 and FS4 product pages. Community and default enablement were not stated in the MIB package release notes.
- Source: https://www.aja.com/support/item/7966

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
