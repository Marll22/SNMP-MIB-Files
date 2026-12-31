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

## SNMP specifications firmware list and Verso

- PEN: 55933
- Notes: SNMP specifications revision 1.2 lists starting firmware for Mezzo, Quattrocanali, Duecanali DSP, Ottocanali, X Series, T Series, TTM, and Loto. The document reprints the legacy amplifier status objects already indexed from the public MIB. It does not print a community string. The Verso user guide says SNMP is enabled on the security page and lists readable status objects without numeric OIDs or a community string.
- Source: https://www.powersoft.com/api/media/file/PS_SNMP_Specs.pdf?v=ms9fkml6
- Source: https://www.powersoft.com/api/media/file/PS_VERSO_UG.pdf?v=ms9fk956

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
