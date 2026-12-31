# Dantherm, Eltek, CE+T, Delta Orion, and BroadWorks

SNMP identification notes for ServiceNow Discovery. MIB modules and OID indexes named here are already stored.

## Dantherm cooling controllers

- PEN: 46651, Dantherm Cooling A/S. Stored `DANTHERM-COOLING-MIB` assigns `danthermCooling` to `{ enterprises 46651 }`.
- sysDescr pattern: LibreNMS matches `FreeCooling Controller, SNMP V1.0`.
- Serial OID: `ccSN` `1.3.6.1.4.1.46651.1.1.46`. LibreNMS reads instance `.0`.
- Firmware OID: `fwVersion` `1.3.6.1.4.1.46651.1.1.51`. LibreNMS reads instance `.0`.
- Name OID: LibreNMS reads `hostName` `1.3.6.1.4.1.46651.1.14.15` instance `.0`.
- Notes: cooling controllers serve equipment rooms. The stored index types `ccSN` as read-write.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dantherm-os.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dantherm-os.yaml
- Source: OID/D/Dantherm/OIDS.csv

## Eltek WebPower

- PEN: 12148, ELTEK Energy AS.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.12148.9`.
- Model OID: `systemSiteInfoControllerType` `1.3.6.1.4.1.12148.9.2.1.3.6`. LibreNMS reads instance `.0`.
- Serial OID: `systemSiteInfoSystemSeriaNum` `1.3.6.1.4.1.12148.9.2.1.3.7`. LibreNMS reads instance `.0`. The stored object name uses that spelling.
- Firmware OID: LibreNMS discovery captures a version from sysDescr with `/ (?<version>\d+\.[\d.]+)/`.
- Notes: stored `ELTEK-DISTRIBUTED-MIB` defines the `.9` identity objects. Older Eltek modules use `.7` and `.8` with the same object names.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eltek-webpower.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eltek-webpower.yaml
- Source: OID/E/Eltek/OIDS.csv

## CE+T TSI

- PEN: 12551, CE+T.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.12551.4.0`. A second rule matches sysDescr `T2S-ETH supervisor for TSI SNMP V1.0`.
- Serial OID: `tsiT2SSerialNumber` `1.3.6.1.4.1.12551.4.1.8.2`. LibreNMS reads that object. Module serial column `tsiModuleSerialNumber` is `1.3.6.1.4.1.12551.4.1.1.1.1.30` and is typed Integer32.
- Firmware OID: `tsiT2SSoftwareVersion` `1.3.6.1.4.1.12551.4.1.8.1`.
- Notes: `CET-TSI-MIB` is stored under `C/CE+T`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cetpower.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cetpower.yaml
- Source: OID/C/CE+T/OIDS.csv

## Delta Orion

- PEN: 20246. IANA lists 20246 as Delta Electronics (Switzerland) AG, formerly Delta Energy Systems (Sweden) AB.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.20246`.
- Firmware OID: `dcSoftwareVersion` `1.3.6.1.4.1.20246.2.3.1.1.1.2.1.4`. LibreNMS reads instance `.0`.
- Model OID: `dcSystemName` `1.3.6.1.4.1.20246.2.3.1.1.1.2.1.2`.
- Serial OID: the stored Delta OID index does not list an Orion serial object.
- Notes: `ORION-BASE-MIB` is stored under `D/Delta`. This Orion controller is distinct from Rose Electronics Orion KVM matrices.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/deltaorion.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/deltaorion.yaml
- Source: OID/D/Delta/OIDS.csv

## BroadWorks

- PEN: 6431, BroadSoft, Inc. LibreNMS labels the OS Cisco BroadWorks.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6431.`.
- Serial OID: LibreNMS BroadWorks discovery does not name a serial object.
- Other useful OIDs: calls per second `bwCallpCallsPerSecond` `1.3.6.1.4.1.6431.1.2.7.1.12`.
- Notes: BroadWorks application, media, and network server modules are stored under `B/Broadsoft`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/broadworks.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/broadworks.yaml
- Source: OID/B/Broadsoft/OIDS.csv

## ServiceNow use

Classify Dantherm from sysDescr `FreeCooling Controller, SNMP V1.0` and read `ccSN.0`. Classify Eltek WebPower on `1.3.6.1.4.1.12148.9` and read `systemSiteInfoSystemSeriaNum.0`. Classify CE+T on `1.3.6.1.4.1.12551.4.0` and read `tsiT2SSerialNumber`. Classify Delta Orion on `1.3.6.1.4.1.20246` and read `dcSoftwareVersion.0`. Classify BroadWorks on prefix `1.3.6.1.4.1.6431`.
