# Casio

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Network projectors

- PEN: 1082
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: The XJ-UT352WN / XJ-F211WN / XJ-S400WN wired LAN guide documents web-browser control and PJLink Class 1. It does not document an SNMP agent or a MIB download. No public Casio projector MIB was found.
- Source: https://www.casio.com/content/dam/casio/global/support/manuals/projectors/pdf/007-en/x/XJ-UT352WN_XJ-F211WN_XJ-S400WN_Wired_LAN_Guide_EN.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
