# MikroTik RouterOS and Fortinet FortiGate

SNMP identification notes for ServiceNow Discovery. MikroTik and Fortinet modules and OID indexes are already stored.

## MikroTik RouterOS

- PEN: 14988, MikroTik.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.14988.1`.
- sysDescr pattern: LibreNMS discovery regex `/RouterOS (?<version>.+?)(?: \((?<hardware>\d+\.\d+\S*) \([^)]+\))?$/`.
- Model OID: `mtxrBoardName` `1.3.6.1.4.1.14988.1.1.7.8`. LibreNMS reads instance `.0`.
- Serial OID: `mtxrSerialNumber` `1.3.6.1.4.1.14988.1.1.7.3`. LibreNMS reads instance `.0`. The MIB describes this object as the RouterBOARD serial number.
- Firmware OID: LibreNMS discovery reads RouterOS license version `mtxrLicVersion` `1.3.6.1.4.1.14988.1.1.4.4` instance `.0`. RouterBOOT firmware is `mtxrFirmwareVersion` `1.3.6.1.4.1.14988.1.1.7.4` instance `.0`.
- Other useful OIDs: optical receive power column `mtxrOpticalRxPower` `1.3.6.1.4.1.14988.1.1.19.1.1.10`. Optical transmit power column `mtxrOpticalTxPower` `.1.1.19.1.1.9`.
- Notes: CableFree RadioOS documentation uses the same MikroTik enterprise number and is documented separately. RouterOS switches and wireless radios are used in venue and broadcast networks.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/routeros.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/routeros.yaml
- Source: OID/M/MikroTik/OIDS.csv

## Fortinet FortiGate

- PEN: 12356, Fortinet Technologies, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.12356.15` and FortiGate `1.3.6.1.4.1.12356.101.1`.
- Serial OID: stored `FORTINET-CORE-MIB` defines `fnSysSerial` `1.3.6.1.4.1.12356.100.1.1.1`. Older Fortinet modules define `fnSysSerial` `1.3.6.1.4.1.12356.1.2`. LibreNMS discovery reads ENTITY-MIB `entPhysicalSerialNum.1`.
- Firmware OID: `fgSysVersion` `1.3.6.1.4.1.12356.101.4.1.1`. LibreNMS reads instance `.0`.
- Model OID: LibreNMS discovery reads ENTITY-MIB `entPhysicalModelName.1`.
- Notes: FortiGate firewalls are used on AV and broadcast networks. FortiSwitch, FortiAP, and FortiVoice modules are also stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fortigate.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fortigate.yaml
- Source: OID/F/Fortinet/OIDS.csv

## ServiceNow use

Classify RouterOS on sysObjectID `1.3.6.1.4.1.14988.1`, then read `mtxrBoardName`, `mtxrSerialNumber`, and `mtxrLicVersion`. Classify FortiGate on the documented sysObjectIDs, then read `fnSysSerial` or ENTITY-MIB serial and `fgSysVersion`.
