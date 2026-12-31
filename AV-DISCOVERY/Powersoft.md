# Powersoft

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## UNICA amplifiers

- PEN: 55933
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: UNICA status tree 1.3.6.1.4.1.55933.2 includes standby, over-temperature, fan, PoE fault, and power state. Earlier amplifier MIB uses 1.3.6.1.4.1.55933.1.
- SNMP versions: not published in the sources checked
- Notes: UNICA user guide says the amplifiers support SNMP. The public MIB files do not state a default community.
- Source: https://www.powersoft.com/en/document/powersoft-mib-unica-series

## Legacy Powersoft amplifiers (powersoftAmpli)

- PEN: 55933
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: 1.3.6.1.4.1.55933.1.1.1 standby; .1.1.2 overTemperature; .1.1.3 mainsAlarm; .1.1.4 hwProtection; .1.1.5 hwFault.
- SNMP versions: not published in the sources checked
- Notes: From the 2021 Powersoft MIB zip. Same module name as the UNICA MIB, different object tree.
- Source: https://www.powersoft.com/en/document/powersoft-mib

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
