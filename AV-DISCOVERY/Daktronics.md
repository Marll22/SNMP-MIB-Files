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
- Other useful OIDs: Daktronics documents NTCIP objects for VF-2XXX / Vanguard displays, including dmsMsgSourceMode 1.3.6.1.4.1.1206.4.2.3.6.7, shortErrorStatus 1.3.6.1.4.1.1206.4.2.3.9.7.1, pixelFailureTableNumRows 1.3.6.1.4.1.1206.4.2.3.9.7.2, watchdogFailureCount 1.3.6.1.4.1.1206.4.2.3.9.5, and dmsStatDoorOpen 1.3.6.1.4.1.1206.4.2.3.9.6. The live event-log article prints dmsMsgSourceMode as 1.3.6.1.1206.4.2.3.6.7, missing the 4 after 1.3.6.1. The same article now prints PowerSupplyFailures as 1.3.6.1.4.1.1206.3.6.11.1. Those printed forms were not corrected here.
- SNMP versions: the Vanguard VFC controller spec sheet lists NTCIP 1101, 1102, 1103, 1201, 1203, 2001 Class B, 2101, 2104, 2201, 2202, 2301, and 8004. The sheet lists two Ethernet ports and three serial ports.
- Notes: These displays use the NTCIP 1206 branch in addition to the Daktronics enterprise number. Knowledge base article DD3521681 says the VFC community name is changed in Vanguard Get/Set Utility under global, then security, then communityNameAdmin. The article does not print the factory community string. No Daktronics private MIB file was found.
- Source: https://www.daktronics.com/en-us/support/kb/000004821
- Source: https://www.daktronics.com/en-us/support/kb/DD3521681
- Source: https://www.daktronics.com/web-documents/transportation-documents/vanguard-products/hardware-software/specsheet_vanguard_vfc_controller.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
