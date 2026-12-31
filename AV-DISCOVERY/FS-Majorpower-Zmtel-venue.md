# FS switches, Majorpower, C&C Power, Zmtel, and related venue devices

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored. Numeric OIDs are from the stored indexes and `snmptranslate`.

## FS.COM switches

- PEN: 52642, FS.COM INC. LibreNMS also matches 51134, 27975, and 12345. IANA lists 51134 as JWIPC TECHNOLOGY DEVELOPMENT LTD., 27975 as Centec Networks Inc., and 12345 as VWB Group.
- sysObjectID: LibreNMS FS switch detection matches those four enterprise prefixes.
- Model OID: LibreNMS tries `SWITCH::lswSlotCurrentType.1.1`, `FS-MIB::swProdName.0`, and ENTITY-MIB `entPhysicalName.1`. The stored index records `swProdName` `1.3.6.1.4.1.52642.2.1.45.1.1.5.1`. `snmptranslate` resolved instance `.0`.
- Serial OID: LibreNMS tries `SWITCH::lswSlotSerialNo.1.1`, `FS-MIB::swSerialNumber.1`, and ENTITY-MIB serial instances `.1` and `.2`. The stored index records `swSerialNumber` column `1.3.6.1.4.1.52642.2.1.45.1.1.3.1.10`. `snmptranslate` resolved instance `.1`. It also resolved `lswSlotSerialNo.1.1` as `1.3.6.1.4.1.27975.37.1.5.1.10.1.1`.
- Firmware OID: LibreNMS tries `SWITCH::version.0`, `FS-MIB::swOpCodeVer.1`, and ENTITY-MIB `entPhysicalSoftwareRev.1`. The stored index records `swOpCodeVer` column `1.3.6.1.4.1.52642.2.1.45.1.1.3.1.6`.
- FS BDCOM rebrand: LibreNMS says Fiberstore S3900-R switches are rebranded BDCOM units with enterprise 52642 in place of 3320. Discovery reads `nmscardSerial` instances `.0` and `.1`. The stored BDCOM index records that column at `1.3.6.1.4.1.3320.3.6.10.1.4`. Confirm the enterprise prefix on a walk before using the BDCOM number for an FS-branded unit.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-switch.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fs-bdcom.yaml
- Source: OID/F/FS/OIDS.csv

## Majorpower Majortel DC plant

- PEN: 40865, Majorpower Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.40865`.
- Model OID: `modelname` `1.3.6.1.4.1.40865.1.2`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `controllerswversion` `1.3.6.1.4.1.40865.1.3`. `snmptranslate` resolved instance `.0`.
- Serial OID: the stored `ARHANGELSK-GLOBAL-REG` module does not define a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/mts-com.yaml
- Source: OID/M/Majorpower/OIDS.csv

## C&C Power Commander plus and BKE

- C&C Power PEN: 18642, C&C Power, Inc. LibreNMS matches sysObjectID prefix `1.3.6.1.4.1.18642.`. The stored `CCPOWER-MIB` defines voltage, current, and alarm objects and does not define a serial object. LibreNMS has a detection file and no discovery identity module.
- BKE PEN: 27533, BKE a.s. LibreNMS matches `1.3.6.1.4.1.27533`. Discovery polls battery temperature and power state and does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/commander-plus.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bke.yaml

## Zmtel, WIS bridge, Tandberg Magnum, MRV LambdaDriver, and SuperCap

- Zmtel PEN: 38595. IANA lists 38595 as Shanghai Zhongmi Communication Technology CO.,LTD. LibreNMS labels the OS Zmtel Greenpacket and matches `1.3.6.1.4.1.38595.10`.
- Zmtel model OID: `modelName` `1.3.6.1.4.1.38595.10.1.3`. `snmptranslate` resolved instance `.0`.
- Zmtel serial OID: `SN` `1.3.6.1.4.1.38595.10.1.5`. `snmptranslate` resolved instance `.0`.
- Zmtel firmware OID: `softwareVersion` `1.3.6.1.4.1.38595.10.1.7`. `snmptranslate` resolved instance `.0`.
- WIS PEN: 62821, WIS NETWORKS LIMITED. LibreNMS matches `1.3.6.1.4.1.62821.1.4`. No WIS discovery identity module was present.
- Tandberg Magnum sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3073.2.`. IANA lists 3073 as Exabyte Corporation. No Magnum discovery identity module was present.
- MRV LambdaDriver: LibreNMS matches sysDescr starting `LambdaDriver`. Serial remains `nbDevIdHardwareSerialUnit` `1.3.6.1.4.1.629.1.50.16.4.3.2`.
- SuperCap: LibreNMS detects the battery system when `SUPERCAPBATTERY-MIB::BMS01-AmbientTemperature` exists. Discovery does not name a serial object. The detection OID uses the experimental branch `1.3.6.1.2.1.555`.
- Angenieux: lens servo units use Cooke /i and Angenieux remote protocols. No Angenieux lens MIB was found.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zmtel.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wis-bridge.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/magnum.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/mrvld.yaml
- Source: OID/Z/ZMTel/OIDS.csv

## ServiceNow use

Classify FS switches on the enterprise prefixes above and read `swSerialNumber.1` when that column responds. Classify Zmtel on `1.3.6.1.4.1.38595.10` and read `SN.0`. Classify Majorpower on `1.3.6.1.4.1.40865` and read `modelname.0` and `controllerswversion.0`.
