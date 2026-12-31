# Server Technology, Enlogic, CyberPower, and Tripp Lite

SNMP identification notes for ServiceNow Discovery. MIB modules and OID indexes named here are already stored. Rack PDU follow-up notes already list earlier Server Technology, CyberPower, and Tripp Lite values. This file adds the LibreNMS classification and discovery objects.

## Server Technology Sentry

- PEN: 1718, Server Technology Inc.
- Sentry3 sysObjectID: LibreNMS matches `1.3.6.1.4.1.1718.3`.
- Sentry3 model OID: `towerModelNumber` column `1.3.6.1.4.1.1718.3.2.1.1.7`. LibreNMS reads instance `.1`. `snmptranslate` resolved that instance.
- Sentry3 serial OID: LibreNMS reads `towerProductSN` column `1.3.6.1.4.1.1718.3.2.1.1.6` instance `.1`. NIC serial `systemNICSerialNumber` is `1.3.6.1.4.1.1718.3.1.2`.
- Sentry3 firmware OID: `systemVersion` `1.3.6.1.4.1.1718.3.1.1`. LibreNMS reads instance `.0` and captures the version after `Version`.
- Sentry4 sysObjectID: LibreNMS matches `1.3.6.1.4.1.1718.4`.
- Sentry4 model OID: LibreNMS reads `st4UnitModel` column `1.3.6.1.4.1.1718.4.1.2.2.1.5` instance `.1`. Product name `st4SystemProductName` is `1.3.6.1.4.1.1718.4.1.1.1.1`.
- Sentry4 serial OID: LibreNMS reads `st4UnitProductSN` column `1.3.6.1.4.1.1718.4.1.2.2.1.4` instance `.1`. NIC serial `st4SystemNICSerialNumber` is `1.3.6.1.4.1.1718.4.1.1.1.5`.
- Sentry4 firmware OID: `st4SystemFirmwareVersion` `1.3.6.1.4.1.1718.4.1.1.1.3`. LibreNMS reads instance `.0`.
- Notes: Sentry PDUs power AV racks. Stored modules are `SENTRY3-MIB` and `SENTRY4-MIB`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sentry3.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sentry3.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sentry4.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sentry4.yaml
- Source: OID/S/Server Technology/OIDS.csv

## Enlogic PDU

- PEN: 38446. IANA lists 38446 as nVent Electric PLC. LibreNMS labels the OS enLogic PDU.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.38446.`.
- Model OID: `pduNamePlateModelNumber` column `1.3.6.1.4.1.38446.1.1.2.1.10` in stored `ENLOGIC-PDU2-MIB`. The older `ENLOGIC-PDU-MIB` uses the same column number.
- Serial OID: `pduNamePlateSerialNumber` column `1.3.6.1.4.1.38446.1.1.2.1.12` in `ENLOGIC-PDU2-MIB`. The older PDU MIB places serial at column `.1.11`.
- Firmware OID: `pduNamePlateFirmwareVersion` column `1.3.6.1.4.1.38446.1.1.2.1.14` in `ENLOGIC-PDU2-MIB`. The older PDU MIB places firmware at column `.1.13`.
- MAC OID: `pduNamePlateMACAddress` column `1.3.6.1.4.1.38446.1.1.2.1.8`.
- Other useful OIDs: unit active power column `pduUnitStatusActivePower` `1.3.6.1.4.1.38446.1.2.4.1.4`.
- Notes: LibreNMS Enlogic discovery polls power sensors and does not name model, serial, or firmware objects. Walk the nameplate table to learn the unit index. `snmptranslate` resolved the PDU2 column OIDs.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/enlogic-pdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/enlogic-pdu.yaml
- Source: OID/E/Enlogic/OIDS.csv

## CyberPower

- PEN: 3808. IANA lists 3808 as Cyber Power System Inc. Stored `CPS-MIB` assigns `cps` to `{ enterprises 3808 }`.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3808` and excludes sysDescr `Power Management Card`.
- UPS model OID: `upsBaseIdentModel` `1.3.6.1.4.1.3808.1.1.1.1.1.1`. LibreNMS reads instance `.0`.
- UPS serial OID: `upsAdvanceIdentSerialNumber` `1.3.6.1.4.1.3808.1.1.1.1.2.3`. LibreNMS reads instance `.0`.
- UPS firmware OID: `upsAdvanceIdentFirmwareRevision` `1.3.6.1.4.1.3808.1.1.1.1.2.1`. LibreNMS reads instance `.0`.
- ePDU model OID: `ePDUIdentModelNumber` `1.3.6.1.4.1.3808.1.1.3.1.5`. LibreNMS reads instance `.0`.
- ePDU serial OID: `ePDUIdentSerialNumber` `1.3.6.1.4.1.3808.1.1.3.1.6`. LibreNMS reads instance `.0`.
- ePDU firmware OID: `ePDUIdentFirmwareRev` `1.3.6.1.4.1.3808.1.1.3.1.3`. LibreNMS reads instance `.0`.
- Notes: CyberPower UPS and ePDU units are used on AV racks. The stored index already records these objects. A later public MIB download returned HTTP 405 in an earlier pass, so the stored 2017 `CPS-MIB` was left in place.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cyberpower.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/cyberpower.yaml
- Source: OID/C/CyberPower/OIDS.csv

## Tripp Lite PowerAlert and console servers

- PEN: 850, Tripp Lite.
- PowerAlert sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.850` and excludes console servers `1.3.6.1.4.1.850.1.5` and `1.3.6.1.4.1.850.1.7`. A second rule matches sysDescr `POWERALERT`.
- PowerAlert model OID: LibreNMS reads UPS-MIB `upsIdentModel.0` `1.3.6.1.2.1.33.1.1.2.0`. LX model column `tlpDeviceModel` is `1.3.6.1.4.1.850.1.1.1.2.1.5`.
- PowerAlert serial OID: LibreNMS reads `1.3.6.1.4.1.850.100.1.1.2.0`. Stored `TRIPPLITE-12X` names that object `tlUpsIdentSerialNum`. `snmptranslate` resolved the instance. LX serial column `tlpDeviceIdentSerialNum` is `1.3.6.1.4.1.850.1.1.2.1.1.5`.
- PowerAlert firmware OID: LibreNMS reads UPS-MIB `upsIdentAgentSoftwareVersion.0` and `upsIdentUPSSoftwareVersion.0`. LX firmware column `tlpDeviceIdentFirmwareVersion` is `1.3.6.1.4.1.850.1.1.2.1.1.4`.
- Console sysObjectID: LibreNMS matches `1.3.6.1.4.1.850.1.5` and `1.3.6.1.4.1.850.1.7`.
- Console model and firmware: LibreNMS parses sysDescr with `/^TrippLite (?<hardware>[^ ,]+), .* Version (?<version>[^ ]+) .*/`.
- Notes: the stored 2019 `TRIPPLITE-PRODUCTS` module is the committed copy. A 2021 public module failed `smilint` in an earlier pass and was not committed.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/poweralert.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/poweralert.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/trippliteconsole.yaml
- Source: OID/T/Tripp Lite/OIDS.csv

## Infinera IQNOS classification

- PEN: 21296. IANA lists 21296 as Nokia, formerly Infinera Corp.
- sysObjectID: LibreNMS IQNOS detection matches prefix `1.3.6.1.4.1.21296`.
- Serial OID: `chassisInstalledSerialNumber` column `1.3.6.1.4.1.21296.2.2.2.1.13.1.1.5`. The stored OID index records that column. A combined `snmptranslate` against other vendor directories resolved a different object with the same name, so the Infinera index is the source used here.
- Notes: DTN, Groove, XTM, and PON notes are already in the Ubiquiti/Ciena/Ekinops/Infinera transport file. Infinera modules stay under `I/Infinera`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/iqnos.yaml
- Source: OID/I/Infinera/OIDS.csv

## ServiceNow use

Classify Sentry3 on `1.3.6.1.4.1.1718.3` and Sentry4 on `1.3.6.1.4.1.1718.4`, then read the unit serial instance `.1`. Classify Enlogic on prefix `1.3.6.1.4.1.38446` and walk the PDU2 nameplate serial column. Classify CyberPower on prefix `1.3.6.1.4.1.3808` unless sysDescr is `Power Management Card`, then read the UPS or ePDU serial. Classify Tripp Lite PowerAlert on PEN 850 except the console sysObjectIDs, and read serial `1.3.6.1.4.1.850.100.1.1.2.0`. Classify Infinera IQNOS on prefix `1.3.6.1.4.1.21296` and read `chassisInstalledSerialNumber`.
