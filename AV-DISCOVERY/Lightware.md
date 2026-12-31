# Lightware

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Taurus UCX HC40 and related Taurus devices with SNMP firmware

- PEN: 66014
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.66014.1.1.2
- Serial OID: not published in the sources checked
- Firmware OID: not published in the sources checked
- MAC OID: Device label .1.1.1; CPU temperature .1.1.3; health status .1.1.4; Ethernet link status .1.2.<port>. Also HOST-RESOURCES hrProcessorLoad and UCD memAvailReal 1.3.6.1.4.1.2021.4.6.0.
- Other useful OIDs: SNMPv3 only on the documented UCX firmware.
- SNMP versions: UCX manual says SNMP monitoring is disabled by default and is available from firmware v2.23.0 on HC40 models. Taurus news says SNMPv3 from firmware v1.20.0. No public MIB file was listed on the product download table checked.
- Notes: https://assets.prod.pim.lightware.com/assets/File-Downloads/Guides-and-Manuals/User-Manual/UCX_series_UserManual.pdf
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
