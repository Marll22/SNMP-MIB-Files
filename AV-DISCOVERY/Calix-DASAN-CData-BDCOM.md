# Calix, DASAN, C-Data, and BDCOM optical access

SNMP identification notes for ServiceNow Discovery. Modules and OID indexes named here are already stored.

## Calix

- PEN: 6321, Calix Networks, Inc.
- sysObjectID: LibreNMS Calix Legacy matches `1.3.6.1.4.1.6321.1.2.3` and `1.3.6.1.4.1.6321.2.1.1`. LibreNMS AXOS matches prefix `1.3.6.1.4.1.6321.1.2.4`. Stored `CALIX-PRODUCT-MIB` registers E7-2 as `e7x2` `1.3.6.1.4.1.6321.1.2.2.5.3` and E7-20 as `e7x20` `1.3.6.1.4.1.6321.1.2.2.5.4`.
- Serial OID: E7 chassis serial `e7SystemChassisSerialNumber` `1.3.6.1.4.1.6321.1.2.2.2.1.7.10`. AXOS chassis serial `axosSystemChassisSerialNumber` `1.3.6.1.4.1.6321.1.2.4.2.5.10`. LibreNMS AXOS discovery reads instance `.0`. E5 chassis serial column `iesChassisSerialNumber` is `1.3.6.1.4.1.6321.1.2.3.4.98.1.2.1.3` on E5-121. LibreNMS legacy discovery reads `iesChassisSerialNumber.0.0`.
- MAC OID: E7 chassis MAC `e7SystemChassisMacAddress` `1.3.6.1.4.1.6321.1.2.2.2.1.7.11`. AXOS chassis MAC `axosSystemChassisMacAddress` `1.3.6.1.4.1.6321.1.2.4.2.5.11`.
- Firmware OID: E5-121 slot firmware column `iesSlotModuleFWVersion` `1.3.6.1.4.1.6321.1.2.3.4.98.1.3.1.4`. LibreNMS legacy discovery reads instance `.0.0`.
- Model OID: E5-121 slot description column `iesSlotModuleDescr` `1.3.6.1.4.1.6321.1.2.3.4.98.1.3.1.3`. ONT model `aeOntModelNum` `1.3.6.1.4.1.6321.1.2.5.4.2`.
- Notes: The stored `CALIX-PRODUCT-MIB` does not contain the AXOS product registrations. AXOS serial and MAC objects are in stored `AXOS-SYSTEM-MIB`. The numeric AXOS serial OID is confirmed by the LibreNMS MIB browser root `1.3.6.1.4.1.6321.1.2.4.2.5`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/calix.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/axos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/axos.yaml
- Source: OID/C/Calix/OIDS.csv

## DASAN

- PEN: 6296, Dasan Co., Ltd.
- sysObjectID: LibreNMS DASAN NOS matches prefixes `1.3.6.1.4.1.6296.1.2` and `1.3.6.1.4.1.6296.1.21`. Stored products MIB registers GEPON under `dasanGEPON` `1.3.6.1.4.1.6296.1.10`.
- sysDescr pattern: LibreNMS discovery regex `#(?(?<hardware>.+) NOS (?<version>[^/]+)#`.
- Serial OID: `dsSerialNumber` `1.3.6.1.4.1.6296.9.1.1.1.19`. LibreNMS reads instance `.0`.
- Firmware OID: `dsOsVersion` `1.3.6.1.4.1.6296.9.1.1.1.3`. LibreNMS reads instance `.0`.
- Other useful OIDs: GPON ONU serial column `sleGponOnuSerial` `1.3.6.1.4.1.6296.101.23.3.1.1.4`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dasan-nos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dasan-nos.yaml
- Source: OID/D/DASAN/OIDS.csv

## C-Data

- PEN: 34592, Shenzhen C-Data Technology Co., Ltd. LibreNMS detection uses the NSCRTV tree, PEN 17409.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.17409` and excludes `1.3.6.1.4.1.17409.1`.
- Serial OID: LibreNMS reads `1.3.6.1.4.1.17409.2.3.1.1.13`. Stored `NSCRTV-FTTX-EPON-MIB` names that object `devSn`. The same numeric OID is `Save` in `NSCRTV-EPON-SYSTEM-MIB`, so confirm the module on the device. Private chassis serial `chassisFactorySerial` `1.3.6.1.4.1.34592.1.3.1.3.2` is described as reserved for future use.
- Firmware OID: LibreNMS reads `bSoftwareVersion` `1.3.6.1.4.1.17409.2.3.1.3.1.1.9` instance `.1.0`, and private `ponCardFwVer` `1.3.6.1.4.1.34592.1.3.1.5.2.1.1.5`.
- Model OID: LibreNMS reads `bHardwareVersion` `1.3.6.1.4.1.17409.2.3.1.3.1.1.7` instance `.1.0`, and private `ponCardHwRev` `1.3.6.1.4.1.34592.1.3.1.5.2.1.1.4`.
- MAC OID: NSCRTV inband MAC `inbandMacAddress` `1.3.6.1.4.1.17409.2.3.1.1.6`.
- Notes: C-Data OLTs appear on broadcast and venue fiber plants. NSCRTV modules are stored under `N/NSCRTV`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cdata.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cdata.yaml
- Source: OID/C/C-Data/OIDS.csv
- Source: OID/N/NSCRTV/OIDS.csv

## BDCOM

- PEN: 3320, Shanghai Baud Data Communication Development Corp.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3320.1`.
- sysDescr pattern: LibreNMS discovery regex `/BDCOM\(tm\) (?<hardware>[A-Z0-9]+) Software, Version (?<version>.*)\nCompiled: .*\n.*,Serial num:(?<serial>[0-9]+)/`. A published walk of a Teleste G48S showed sysObjectID `1.3.6.1.4.1.3320.1.143.0` and sysDescr text `Teleste Corporation Internetwork Operating System Software` with `Serial num:`.
- Model OID: `nmscardDescr` `1.3.6.1.4.1.3320.3.6.10.1.3`. LibreNMS reads instances `.0` and `.1`.
- Serial OID: `nmscardSerial` `1.3.6.1.4.1.3320.3.6.10.1.4`. LibreNMS reads instances `.0` and `.1`.
- Firmware OID: `nmscardSwVersion` `1.3.6.1.4.1.3320.3.6.10.1.6`. LibreNMS reads instances `.0` and `.1`.
- Other useful OIDs: GPON ONU serial column `onuSerialNum` `1.3.6.1.4.1.3320.10.3.1.1.4`.
- Notes: BDCOM modules and the OID index are already stored. Pull request #14 does not change BDCOM files.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bdcom.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/bdcom.yaml
- Source: https://github.com/librenms/librenms/issues/2878
- Source: OID/B/BDCOM/OIDS.csv

## ServiceNow use

Classify Calix on the documented legacy and AXOS sysObjectID prefixes, then read the E7, E5, or AXOS chassis serial. Classify DASAN NOS on the documented prefixes and read `dsSerialNumber`. Classify C-Data on NSCRTV prefix `1.3.6.1.4.1.17409` after excluding `.17409.1`, then confirm whether `1.3.6.1.4.1.17409.2.3.1.1.13` returns a serial. Classify BDCOM on prefix `1.3.6.1.4.1.3320.1` and read `nmscardSerial`.
