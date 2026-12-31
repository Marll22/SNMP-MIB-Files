# Christie

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Cinema and projector families matching sysObjectID prefix 1.3.6.1.4.1.25766

- PEN: 25766
- sysObjectID: prefix 1.3.6.1.4.1.25766
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.25766.1.12.1.1.2.1.0
- Serial OID: 1.3.6.1.4.1.25766.1.12.1.1.2.4.0
- Firmware OID: 1.3.6.1.4.1.25766.1.12.1.1.2.7.0
- MAC OID: not published in the sources checked
- Other useful OIDs: Lamp hours 1.3.6.1.4.1.25766.1.12.1.1.3.5.1.6.1. LibreNMS snmprec for a Solaria unit shows sysDescr Solaria and sysObjectID 1.3.6.1.4.1.25766.1.12.1.4.
- SNMP versions: SNMPv2 and SNMPv3 are documented on cinema manuals.
- Notes: Christie MIBs are downloaded from the projector and are not published for redistribution. Some Christie-branded installation projectors such as LHD720i were manufactured by Hitachi and may answer with net-snmp sysObjectID 1.3.6.1.4.1.8072.3.2.10.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/christie-projector.yaml

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
