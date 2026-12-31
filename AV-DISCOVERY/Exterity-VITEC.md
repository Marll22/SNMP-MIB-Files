# Exterity / VITEC

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## AvediaPlayer receivers

- PEN: 28194
- sysObjectID: prefix 1.3.6.1.4.1.28194; r9200 and r9210 reported as 1.3.6.1.4.1.28194.2
- sysDescr pattern: not published in the sources checked
- Model OID: not published in the sources checked
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: LibreNMS reads hardware from 1.3.6.1.4.1.28194.1.37.0 and firmware from sysDescr regex avr-hd. BMC lists some AvediaPlayer units with generic net-snmp sysObjectID 1.3.6.1.4.1.8072.3.2.10.
- Other useful OIDs: none recorded
- SNMP versions: Use both sysObjectID and sysDescr. A generic net-snmp sysObjectID is not enough to classify these receivers.
- Notes: https://docs.helixops.ai/bin/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-devices/Exterity-2/
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
