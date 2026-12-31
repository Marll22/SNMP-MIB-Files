# Riedel

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## MediorNet

- PEN: 23056
- sysObjectID: 1.3.6.1.4.1.23056.2
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.23056.2.9
- Serial OID: 1.3.6.1.4.1.23056.2.5
- Firmware OID: not published in the sources checked
- MAC OID: Name .2.3; location .2.7; temperature .2.11; fan speed .2.10; PSU status .2.13 and .2.14. LibreNMS extracts hardware from sysDescr with regex MediorNet.
- Other useful OIDs: none recorded
- SNMP versions: LibreNMS detects MediorNet by sysObjectID prefix .1.3.6.1.4.1.23056.2. ARTIST-MIB is listed by Domotz but was not found as a public file. Riedel SNMP Agent downloads require a MyRiedel login.
- Notes: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mediornet.yaml
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
