# Planar Systems

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Clarity Matrix / Planar displays using PLANAR-DISPLAY-MIB

- PEN: 19125
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.19125.1.10.1
- Serial OID: 1.3.6.1.4.1.19125.1.80.1.1.3 (plnrSNValue column)
- Firmware OID: 1.3.6.1.4.1.19125.1.70.1.1.3 (plnrVersionValue column)
- MAC OID: not published in the sources checked
- Other useful OIDs: Input status 1.3.6.1.4.1.19125.1.20.1; fan table under .1.50; temperature table under .1.60.
- SNMP versions: not published in the sources checked
- Notes: MIB extracted from the Planar Clarity Matrix G2 WallNet manual. SNMP version and community were not stated in the extracted MIB.
- Source: Planar Clarity Matrix G2 WallNet manual MIB listing

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.

## UltraRes community and object names

- PEN: 19125
- Notes: The UltraRes installation guide says the default read-only community string is `public`. SNMP monitoring is available if the SNMP option is enabled in the web browser settings. The guide names plnrSN1 for serial number. The stored MIB uses plnrSNValue. Confirm the live serial object with a walk.
- Source: https://res.cloudinary.com/iwh/image/upload/q_auto,g_center/assets/1/26/UR8450-User-Manual.pdf
