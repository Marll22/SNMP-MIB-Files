# Daktronics

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Vanguard display controllers

- PEN: 5083
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Daktronics documents NTCIP objects for VF-2XXX / Vanguard displays, including dmsMsgSourceMode 1.3.6.1.4.1.1206.4.2.3.6.7, shortErrorStatus 1.3.6.1.4.1.1206.4.2.3.9.7.1, pixelFailureTableNumRows 1.3.6.1.4.1.1206.4.2.3.9.7.2, watchdogFailureCount 1.3.6.1.4.1.1206.4.2.3.9.5, and dmsStatDoorOpen 1.3.6.1.4.1.1206.4.2.3.9.6. One listed object, PowerSupplyFailures, is printed as 1.3.6.1.1206.3.6.11.1 in the same article, missing the 4 after 1.3.6.1. That printed form was not corrected here.
- SNMP versions: not published in the sources checked
- Notes: These displays use the NTCIP 1206 branch in addition to the Daktronics enterprise number. No Daktronics private MIB file was found.
- Source: https://www.daktronics.com/en-us/support/kb/000004821

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
