# Polycom / Poly

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## RealPresence Group and endpoints using POLYCOM-ENDPOINT-MIB

- PEN: 13885
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.13885.101.1.1.4
- Model OID: 1.3.6.1.4.1.13885.101.1.1.5
- Serial OID: 1.3.6.1.4.1.13885.101.1.1.1
- Firmware OID: not published in the sources checked
- MAC OID: Legacy video products use enterprise 2684. RMX MCU sysObjectID 1.3.6.1.4.1.13885.9.1.10.1 is listed by Netdata as RMX 2000.
- Other useful OIDs: v1 and v2c on Group Series 4.0; v1, v2c, and v3 on Group Series 6.0.
- SNMP versions: Administrator guides give default read-only community public. MIBs download from the device web UI. SNMP must be enabled. LibreNMS polycomLens detection file lists sysObjectID .1.3.6.1.4.1.2684 with a comment naming DELLEMC-OS10; that detection entry looks wrong and should not be copied into a classifier.
- Notes: https://help.polycom.com/ or device Admin Settings > Servers > SNMP; Group Series admin guide
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
