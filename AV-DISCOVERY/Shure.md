# Shure

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## MXA, ANI, P300, ULX-D and related network devices

- PEN: 49563
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Shure port documentation lists SNMP 161/162 as not supported on MXA conferencing devices. ULX-D control is TCP 2202 command strings. Dante cards may use UDP 162 for Dante, which is not a Shure SNMP agent.
- SNMP versions: not published in the sources checked
- Notes: Do not classify these Shure devices as SNMP-manageable from the published port lists.
- Source: https://www.shure.com/en-US/docs/systemrequirements/device-ports

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
