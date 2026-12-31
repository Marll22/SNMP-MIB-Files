# Data Domain and Cisco wireless LAN controllers

SNMP identification notes for ServiceNow Discovery. Pull request #14 adds `D/Data Domain/DATA-DOMAIN-MIB.mib` and `OID/D/Data Domain/OIDS.csv`, so this branch does not add or change those files. Cisco modules and the Cisco OID index are already stored.

## Data Domain

- PEN: 19746, Data Domain, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.19746.3.1`.
- sysDescr pattern: LibreNMS discovery regex `/Data Domain OS (?<version>.*)/`.
- Model OID: LibreNMS reads `systemHardwareDevice`. The PR #14 index records that column as `1.3.6.1.4.1.19746.1.13.2.1.1.4`. System model `systemModelNumber` is `1.3.6.1.4.1.19746.1.13.1.4`.
- Serial OID: `systemSerialNumber` `1.3.6.1.4.1.19746.1.13.1.1`.
- Firmware OID: LibreNMS discovery uses the sysDescr version capture.
- Notes: media servers and backup targets use these systems. This branch does not store the Data Domain MIB.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/datadomain.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/datadomain.yaml
- Source: pull request #14 `OID/D/Data Domain/OIDS.csv`

## Cisco wireless LAN controller

- PEN: 9, Cisco. AireSpace objects use PEN 14179.
- sysDescr pattern: LibreNMS matches `Cisco Controller` and `Cisco Business Wireless`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalModelName.1`, with fallback `entPhysicalName.1`. AireSpace model `agentInventoryMachineModel` is `1.3.6.1.4.1.14179.1.1.1.3`.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1`. AireSpace serial `agentInventorySerialNumber` is `1.3.6.1.4.1.14179.1.1.1.4`.
- Firmware OID: LibreNMS reads ENTITY-MIB `entPhysicalSoftwareRev.1`.
- MAC OID: `agentInventoryBurnedInMacAddress` `1.3.6.1.4.1.14179.1.1.1.9`.
- Notes: Cisco WLC units manage access points used by AV and collaboration networks. Cisco modules and `OID/C/Cisco/OIDS.csv` are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscowlc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscowlc.yaml
- Source: OID/C/Cisco/OIDS.csv

## ServiceNow use

Classify Data Domain on `1.3.6.1.4.1.19746.3.1` and read `systemSerialNumber` from the PR #14 MIB. Classify Cisco WLC from sysDescr `Cisco Controller` or `Cisco Business Wireless` and read ENTITY-MIB serial, with `agentInventorySerialNumber` as the AireSpace serial.
