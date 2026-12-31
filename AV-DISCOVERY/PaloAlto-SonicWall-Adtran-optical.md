# Palo Alto, SonicWall, Adtran, Omnitron, Cyan, Electroline, and DrayTek

SNMP identification notes for ServiceNow Discovery. Pull request #14 added Adtran CND modules, the Electroline `DMON-COMMON-MIB`, and the DrayTek and Electroline OID indexes. This branch does not change those files.

## Palo Alto Networks

- PEN: 25461.
- sysDescr pattern: LibreNMS matches `Palo Alto Networks`.
- Model OID: `panChassisType` `1.3.6.1.4.1.25461.2.1.2.2.1`. LibreNMS reads instance `.0`.
- Serial OID: `panSysSerialNumber` `1.3.6.1.4.1.25461.2.1.2.1.3`. LibreNMS reads instance `.0`.
- Firmware OID: `panSysSwVersion` `1.3.6.1.4.1.25461.2.1.2.1.1`. LibreNMS reads instance `.0`.
- Notes: Palo Alto firewalls are used on AV and broadcast networks. Palo Alto modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/panos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/panos.yaml
- Source: OID/P/Palo Alto Networks/OIDS.csv

## SonicWall

- PEN: 8741.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.8741.` and also `1.0.3.0.6.0.1.0`.
- Model OID: `snwlSysModel` `1.3.6.1.4.1.8741.2.1.1.1`. LibreNMS reads instance `.0`.
- Serial OID: `snwlSysSerialNumber` `1.3.6.1.4.1.8741.2.1.1.2`. LibreNMS reads instance `.0`.
- Firmware OID: `snwlSysFirmwareVersion` `1.3.6.1.4.1.8741.2.1.1.3`. ROM version is `snwlSysROMVersion` `1.3.6.1.4.1.8741.2.1.1.4`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sonicwall.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sonicwall.yaml
- Source: OID/S/SonicWall/OIDS.csv

## Adtran AOS

- PEN: 664, ADTRAN, Inc.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.664`. A second rule matches sysDescr `NetVanta`.
- Model OID: `adAOSDeviceProductName` `1.3.6.1.4.1.664.5.53.1.1.12`. LibreNMS reads instance `.0`.
- Serial OID: `adAOSDeviceSerialNumber` `1.3.6.1.4.1.664.5.53.1.1.13`. LibreNMS reads instance `.0`. The stored module is `N/NetVanta/ADTRAN-AOSUNIT.mib`.
- Firmware OID: `adAOSDeviceVersion` `1.3.6.1.4.1.664.5.53.1.1.14`. LibreNMS reads instance `.0`.
- Notes: Pull request #14 added additional Adtran CND modules. This branch does not change Adtran files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adtran-aos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adtran-aos.yaml

## Omnitron iConverter

- PEN: 7342.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.7342.5.`.
- sysDescr pattern: LibreNMS discovery regex `/Omnitron iConverter (?<hardware>.+) v(?<version>\S+) s\/n (?<serial>\S+)/`.
- Serial OID: LibreNMS reads `OMNITRON-MIB::serialnum.1.1`. Stored index places `serialnum` at `1.3.6.1.4.1.7342.1.1.1.7`. Module serial column `modserialnum` is `1.3.6.1.4.1.7342.2.1.2.1.11`.
- Notes: Omnitron media converters are used on AV fiber links. Omnitron modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/omnitron-iconverter.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/omnitron-iconverter.yaml
- Source: OID/O/Omnitron/OIDS.csv

## Cyan Z-Series

- PEN: 28533. LibreNMS labels the OS Ciena Z-Series.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.28533.`.
- Model OID: `cyanNodeDescription` `1.3.6.1.4.1.28533.5.30.10.1.8`.
- Serial OID: `cyanNodeMfgSerialNumber` `1.3.6.1.4.1.28533.5.30.10.1.19`. Shelf serial column `cyanShelfMfgSerialNumber` is `1.3.6.1.4.1.28533.5.30.20.1.1.1.17`.
- Notes: Cyan modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cyan.yaml
- Source: OID/C/Cyan/OIDS.csv

## Electroline

- PEN: 5802, Electroline Equipment Inc.
- Model OID: stored `ELECTROLINE-COMMON-INVENTORY-MIB` defines `modelNumber` at `1.3.6.1.4.1.5802.1.3.1.4.1.5`.
- Other useful OIDs: hardware type `invHwType` `1.3.6.1.4.1.5802.1.3.1.4.1.1`.
- Notes: No serial object was found in the stored Electroline inventory MIB. Pull request #14 added `DMON-COMMON-MIB` and the Electroline OID index, so this branch does not change those files.
- Source: E/Electroline/ELECTROLINE-COMMON-INVENTORY-MIB.mib

## DrayTek

- PEN: 7367.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.7367`. A second rule matches sysDescr regex `^DrayTek`.
- sysDescr pattern: LibreNMS discovery regex `/Router Model: (?<hardware>[\w ]+), Version: (?<version>[\w\.]+)/`.
- Model OID: pull request #14 indexed `routerModel` `1.3.6.1.4.1.7367.3.1`.
- Firmware OID: pull request #14 indexed `dslVersion` `1.3.6.1.4.1.7367.3.4`.
- Notes: This branch does not change the DrayTek OID index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/draytek.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/draytek.yaml

## ServiceNow use

Classify Palo Alto on sysDescr `Palo Alto Networks` and read `panSysSerialNumber`. Classify SonicWall on prefix `1.3.6.1.4.1.8741` and read `snwlSysSerialNumber`. Classify Adtran AOS on prefix `1.3.6.1.4.1.664` or sysDescr `NetVanta` and read `adAOSDeviceSerialNumber`. Classify Omnitron on prefix `1.3.6.1.4.1.7342.5` and read the sysDescr serial or `serialnum`. Classify Cyan on prefix `1.3.6.1.4.1.28533` and read `cyanNodeMfgSerialNumber`.
