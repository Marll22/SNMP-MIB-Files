# Biamp

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Devio SCR

- PEN: 44457
- sysObjectID: not published in the sources checked
- sysDescr pattern: not published in the sources checked
- Model OID: 1.3.6.1.4.1.44457.1.1.7 (`productId`)
- Serial OID: 1.3.6.1.4.1.44457.1.1.8 (`serialNumber`)
- Firmware OID: 1.3.6.1.4.1.44457.1.1.2 (`appVersion`)
- MAC OID: 1.3.6.1.4.1.44457.1.1.9 (`macAddress`)
- Other useful OIDs: hostname `deviceName` 1.3.6.1.4.1.44457.1.1.1; SNMP agent version `snmpVersion` 1.3.6.1.4.1.44457.1.1.3. Traps cover USB, microphones, line fault, call state, and HDMI connections.
- SNMP versions: SNMPv2c
- Notes: Default read community is `DevioRO` and default write community is `Devio`. The Devio MIB file and its compiled OID index are in open PR #14 and are not duplicated on this branch.
- Source: https://downloads.biamp.com/assets/docs/default-source/control/devio_ii_snmp_mib_documentation_v2-3_sep21.pdf
- Source: https://support.biamp.com/Devio/Configuration/Using_SNMP_with_Devio

## Tesira

- PEN: 44457
- Serial command: Tesira text protocol `DEVICE get serialNumber`. The published example returns `+OK "value":"01842224"`.
- Model and firmware commands: `DEVICE get deviceInfo` returns deviceModel, deviceRevision, serialNumber, firmwareVersion, and ipAddress. `DEVICE get version` returns firmware version.
- Notes: No Tesira SNMP serial OID was published in the sources checked. A third-party monitoring page says Tesira SNMP covers reachability, fault status, and temperature.
- Source: https://tesira-help.biamp.com/System_Control/Tesira_Text_Protocol/Attribute_tables/Service_Addresses/Device.html
- Source: https://downloads.biamp.com/assets/docs/default-source/control/tesira_text_protocol_v4-2_jan22.pdf

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
