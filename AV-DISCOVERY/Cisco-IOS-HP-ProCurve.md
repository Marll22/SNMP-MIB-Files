# Cisco IOS and HP ProCurve

SNMP identification notes for ServiceNow Discovery. Cisco and HP OID indexes are already stored. Pull request #14 changes the Dell OID index after this branch changed it, so this note does not change Dell files.

## Cisco IOS

- PEN: 9.
- sysDescr pattern: LibreNMS matches `Cisco Internetwork Operating System Software`, `IOS (tm)`, `Cisco IOS Software`, and `Global Site Selector`, and excludes `IOS-XE`, `IOSXE`, `LINUX_IOSD`, and `CAT3K_CAA`.
- sysObjectID: LibreNMS also matches IE1000 sysObjectIDs `1.3.6.1.4.1.9.1.2330` through `1.3.6.1.4.1.9.1.2333`.
- Model OID: `chassisModel` `1.3.6.1.4.1.9.5.1.2.16` on Catalyst stack devices. Probe ENTITY-MIB `entPhysicalModelName` when populated.
- Serial OID: `chassisSerialNumberString` `1.3.6.1.4.1.9.5.1.2.19`. Probe ENTITY-MIB `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11`.
- Notes: Cisco collaboration endpoints under PEN 5596 are documented separately. IOS switches are used in AV networks.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ios.yaml

## HP ProCurve and Aruba switches

- PEN: 11.
- sysObjectID: LibreNMS matches prefixes `1.3.6.1.4.1.11.2.3.7.8.5` and `1.3.6.1.4.1.11.2.3.7.11`.
- sysDescr pattern: LibreNMS discovery regexes extract hardware and revision from ProCurve, Aruba, and HPE switch sysDescr strings.
- Serial OID: `hpHttpMgSerialNumber` `1.3.6.1.4.1.11.2.36.1.1.2.9`. LibreNMS reads instance `.0`.
- Firmware OID: `hpSwitchOsVersion` `1.3.6.1.4.1.11.2.14.11.5.1.1.3`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/procurve.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/procurve.yaml

## ServiceNow use

Classify Cisco IOS from the documented sysDescr strings and the IE1000 sysObjectIDs, then read `chassisSerialNumberString` or ENTITY-MIB serial. Classify ProCurve and Aruba switches on the documented sysObjectID prefixes and read `hpHttpMgSerialNumber` and `hpSwitchOsVersion`.
