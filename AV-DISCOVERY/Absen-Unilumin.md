# Absen and Unilumin

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Absen LED displays

- PEN: 54733
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: IANA lists Shenzhen Absen Optoelectronic Co., Ltd. No public Absen MIB was found in LibreNMS or Observium indexes checked earlier, and none was found in this pass.
- Source: https://www.iana.org/assignments/enterprise-numbers

## Unilumin LED displays

- PEN: not registered in the IANA enterprise file checked in this repository
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: not published in the sources checked
- SNMP versions: not published in the sources checked
- Notes: No Unilumin MIB or sysObjectID was found. LED walls from this class of vendor are often monitored through the sending-card vendor, such as NovaStar or Colorlight, rather than a panel MIB.
- Source: OID/IANA-ENTERPRISE-NUMBERS.csv search for Unilumin returned no row

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
