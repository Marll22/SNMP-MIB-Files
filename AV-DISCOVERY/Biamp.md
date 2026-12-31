# Biamp

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Devio SCR

- PEN: 44457
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.44457.1.1.7 productId
- Model OID: 1.3.6.1.4.1.44457.1.1.8
- Serial OID: 1.3.6.1.4.1.44457.1.1.2 appVersion
- Firmware OID: 1.3.6.1.4.1.44457.1.1.9
- MAC OID: Hostname 1.3.6.1.4.1.44457.1.1.1. Traps cover USB, microphones, line fault, call state, and HDMI connections.
- Other useful OIDs: none recorded
- SNMP versions: Devio MIB and OID index are in open PR #14 and are not duplicated in this branch. Facts here are from the public Biamp MIB download.
- Notes: https://support.biamp.com/Devio/Configuration/Using_SNMP_with_Devio
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
