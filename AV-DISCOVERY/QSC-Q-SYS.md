# QSC / Q-SYS

SNMP identification notes for ServiceNow Discovery. Every OID and behavior below is taken from the cited source. Empty cells mean the source did not publish that value.

## Q-SYS Core and older QSC DSP products using QSCAUDIO-MIB

- PEN: 1536 in the MIB; IANA 1531 is QSC Audio Products
- sysObjectID: not published in the sources checked
- sysDescr pattern: 1.3.6.1.4.1.1536.1.2.2.1.1 deviceConfigModelID
- Model OID: 1.3.6.1.4.1.1536.1.1.1
- Serial OID: 1.3.6.1.4.1.1536.1.1.2.1 firmwareMajorVersion plus minor and build
- Firmware OID: not published in the sources checked
- MAC OID: Q-SYS Core inventory objects invDeviceModel, invDeviceName, invDeviceType, and invDeviceStatus are documented, but the Q-SYS Core MIB file was not found as a public download.
- Other useful OIDs: v2c and v3
- SNMP versions: Q-SYS help says SNMP is disabled by default on new Cores. Community is configured by the administrator; no factory community is stated. The public QSC MIB uses enterprise 1536, while IANA lists 1536 as Japan Computer Industry Inc. and 1531 as QSC Audio Products.
- Notes: https://help.qsys.com/Content/Core_Manager/Core_Management/SNMP.htm
- Source: None

## ServiceNow use

Add a Discovery Definition SNMP System OID row only when a sourced sysObjectID is listed. If the device returns a generic net-snmp sysObjectID, classify with sysDescr or a private model OID instead. Put serial, model, and firmware OIDs into a custom SNMP pattern only after a walk confirms the instance exists on the target firmware.
