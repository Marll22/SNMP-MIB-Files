# Barco / wePresent

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## wePresent WiPG and WiCS

- PEN: 7312
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: not published in the sources checked
- Other useful OIDs: Barco KB says to load the wePresent SNMP.mib and use community Awind with SNMPv3. The MIB attachment URL was not retrieved because barco.com returned HTTP 403 to this environment.
- SNMP versions: SNMPv3
- Notes: Community string Awind is stated by Barco.
- Source: https://www.barco.com/en/support/knowledge-base/2719-how-to-use-snmp-on-your-wepresent-device

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
