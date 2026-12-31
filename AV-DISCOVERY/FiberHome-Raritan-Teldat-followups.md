# FiberHome switches and OLTs, FibroLAN MetroStar, Gude ESB, Raritan, and venue follow-ups

SNMP identification notes for ServiceNow Discovery. Modules named here are already stored unless noted. Numeric OIDs are from the stored indexes, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates the Asentria SiteBoss 550 MIB and OID index, so this branch does not change those files.

## FiberHome switches and OLTs

- PEN: 3807, Wuhan Research Institute of Posts and Telecommunications. GEPON modules use 5875, China Advanced Info-Optical Network (CAINONET).
- Switch sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.3807.1.`.
- Switch model OID: `msppDevDescr` `1.3.6.1.4.1.3807.1.8012.2.1.2`. `snmptranslate` resolved instance `.0`. LibreNMS also parses sysDescr with regex `(?<hardware>.*) \(R\) Software, Version (?<version>[^ ,]+),Hw Version (?<features>[^ ,]+)`.
- Switch serial OID: `msppDevSerialNum` `1.3.6.1.4.1.3807.1.8012.2.1.39`. `snmptranslate` resolved instance `.0`.
- Switch firmware OID: `msppDevSwVersion` `1.3.6.1.4.1.3807.1.8012.2.1.4`. `snmptranslate` resolved instance `.0`. Hardware version `msppDevHwVersion` is `1.3.6.1.4.1.3807.1.8012.2.1.3`.
- Switch MAC OID: `msppDevMac` `1.3.6.1.4.1.3807.1.8012.2.1.1`.
- AN5516 sysDescr: LibreNMS matches `AN5516-01`, `AN5516-06`, `AN5516-04`, and `AN5516-04B`.
- OLT firmware OID: `sysSoftVersion` `1.3.6.1.4.1.5875.800.3.9.4.3`. `snmptranslate` resolved instance `.0`. Hardware `sysHardVersion` is `1.3.6.1.4.1.5875.800.3.9.4.4`.
- OLT MAC OID: `sysMac` `1.3.6.1.4.1.5875.800.3.9.4.2`. `snmptranslate` resolved instance `.0`.
- AN6000 sysObjectID: the AN6000 MIB user manual lists AN6000-17 `1.3.6.1.4.1.5875.800.1001.15`, AN6001-G16 `.16`, AN6000-VS `.19`, AN6000-7 `.22`, AN6000-15 `.23`, and AN6000-2 `.24`.
- AN6000 serial: the same manual lists uplink vendor serial column `oltUplinkVendorSn` `1.3.6.1.4.1.5875.800.3.9.3.5.1.15` and PON vendor serial column `oltPonVendorSn` `1.3.6.1.4.1.5875.800.3.9.3.4.1.18`. A chassis serial scalar was not listed in the basic device-information table checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fiberhome-switch.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fiberhome.yaml
- Source: https://backend.intelbras.com/sites/default/files/2025-02/AN6000%20SeriesOptical%20Line%20Terminal%20Equipment%20MIB%20User%20Manual%2001.pdf
- Source: OID/F/FiberHome/OIDS.csv

## FibroLAN MetroStar

- PEN: 4467, Fibrolan.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.4467.100.100.10`.
- Serial OID: module serial column `flMsChassisModuleMvSerialNumber` `1.3.6.1.4.1.4467.100.500.10.20.1.6`. `snmptranslate` resolved instance `.1`.
- Firmware OID: `flMsChassisSwVersion` `1.3.6.1.4.1.4467.100.100.10.4`. `snmptranslate` resolved instance `.0`. MetroStar MV download current version is `1.3.6.1.4.1.4467.100.500.30.1.3`.
- Model: module device type column `flMsChassisModuleMvDeviceType` `1.3.6.1.4.1.4467.100.500.10.20.1.7`.
- Notes: the stored MetroStar MIBs do not define a chassis serial scalar. Confirm ENTITY-MIB on a live walk.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fibrolan-metrostar.yaml
- Source: OID/F/Fibrolan/OIDS.csv

## Gude Expert Sensor Box

- PEN: 28507, Gude Analog- und Digitalsysteme GmbH.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.28507.66` for ESB 7213 and `1.3.6.1.4.1.28507.67` for ESB 7214.
- Serial OID: the stored ESB 7213 and ESB 7214 MIBs do not define a serial, firmware, product-name, or MAC object. Temperature column `esb7213TempSensor` is `1.3.6.1.4.1.28507.66.1.6.1.1.2`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gude-esb.yaml
- Source: OID/G/Gude/OIDS.csv

## Raritan EMX, Dominion KVM, and PDU

- PEN: 13742, Raritan Computer, Inc.
- EMX sysObjectID: LibreNMS matches `1.3.6.1.4.1.13742.8`.
- EMX model OID: `model` `1.3.6.1.4.1.13742.8.1.1.1.14`. `snmptranslate` resolved instance `.0`.
- EMX firmware OID: `firmwareVersion` `1.3.6.1.4.1.13742.8.1.1.1.3`. `snmptranslate` resolved instance `.0`. Hardware `hardwareVersion` is `1.3.6.1.4.1.13742.8.1.1.1.2`.
- EMX MAC OID: `deviceMACAddress` `1.3.6.1.4.1.13742.8.1.1.1.8`. `snmptranslate` resolved instance `.0`.
- EMX serial: the stored EMD-MIB does not define a chassis serial object. External sensor serial column is `externalSensorSerialNumber`.
- Dominion KVM sysObjectID: LibreNMS matches `1.3.6.1.4.1.13742.3.2.10`. The earlier Dominion row recorded serial and firmware without that sysObjectID.
- Dominion serial OID: LibreNMS reads `systemSerialNumber` `1.3.6.1.4.1.13742.3.1.5`. `snmptranslate` resolved instance `.0`. The stored index also lists notification object `serialNumber` `1.3.6.1.4.1.13742.3.24`.
- Dominion firmware OID: `systemFirmwareVersion` `1.3.6.1.4.1.13742.3.1.6`. `snmptranslate` resolved instance `.0`. LibreNMS uses sysDescr as hardware.
- PDU sysObjectID: LibreNMS matches regex `^.1.3.6.1.4.1.13742.[4|6]`.
- PDU model OID: PDU2 `pduModel` column `1.3.6.1.4.1.13742.6.3.2.1.1.3`. LibreNMS reads instance `.1`. Older PDU-MIB uses `objectName` `1.3.6.1.4.1.13742.4.1.1.12`.
- PDU serial OID: PDU2 `pduSerialNumber` column `1.3.6.1.4.1.13742.6.3.2.1.1.4`. LibreNMS reads instance `.1`. Older PDU-MIB `serialNumber` is `1.3.6.1.4.1.13742.4.1.1.2`. `snmptranslate` resolved that scalar.
- PDU firmware OID: PDU2 `boardFirmwareVersion` column `1.3.6.1.4.1.13742.6.3.2.3.1.6`. LibreNMS reads instance `.1.1.1`. Older PDU-MIB `firmwareVersion` is `1.3.6.1.4.1.13742.4.1.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/raritan-emx.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/raritan-kvm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/raritan-pdu.yaml
- Source: OID/R/Raritan/OIDS.csv

## Asentria SiteBoss 360

- PEN: 3052, Asentria Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3052.23.3.2`. The stored MIB names that product node `thisProduct`.
- Model OID: `sysAMProduct` `1.3.6.1.4.1.3052.23.2.16.15.2`. `snmptranslate` resolved instance `.0`. LibreNMS discovery parses sysDescr with `(?<hardware>SiteBoss \S+) (?<version>.*)`.
- Serial OID: `sysAMSerialNumber` `1.3.6.1.4.1.3052.23.2.16.15.3`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `sysAMSoftwareVersion` `1.3.6.1.4.1.3052.23.2.16.15.5`. `snmptranslate` resolved instance `.0`.
- Name OID: `siteName` `1.3.6.1.4.1.3052.23.3.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/siteboss360.yaml
- Source: A/Asentria/SITEBOSS-360-STD-MIB.mib

## Teldat routers

- PEN: 2007, TELDAT, S.A.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2007.`.
- Model OID: `telAdminStatusSystemBoardType` `1.3.6.1.4.1.2007.1.2.1.9`. `snmptranslate` resolved instance `.0`. Board revision is `1.3.6.1.4.1.2007.1.2.1.10`.
- Serial OID: `telAdminStatusSystemNumSerie` `1.3.6.1.4.1.2007.1.2.1.4`. `snmptranslate` resolved instance `.0`. LibreNMS discovery currently parses serial from sysDescr regex `S\/N: (?<serial>\S+)` and leaves the private serial object commented out.
- Firmware OID: `telAdminStatusSystemAppVersion` `1.3.6.1.4.1.2007.1.2.1.6`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/teldat.yaml
- Source: T/Teldat/TELDAT-MIB.mib

## Arris DOCSIS, CMTS, Apex, and D5

- PEN: 4115, Arris Interactive LLC. Apex and DSR modules also use 1166, General Instrument. C4 detection also matches 4998.
- DOCSIS sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.4115` together with sysDescr `ARRIS DOCSIS`.
- DOCSIS serial: standard DOCS-CABLE-DEVICE-MIB `docsDevSerialNumber` `1.3.6.1.2.1.69.1.1.4`. LibreNMS discovery for this OS does not name a private serial object.
- CMTS sysObjectID: LibreNMS matches C3 `1.3.6.1.4.1.4115.1.4.3` and C4 `1.3.6.1.4.1.4998.2.1`, `.2.2`, and `1.3.6.1.4.1.4115.1.9.1`.
- Apex sysObjectID: LibreNMS matches `1.3.6.1.4.1.1166.1.31`. Discovery reads BCS `identUnitModel.0`, `identSerialNumber.0`, and `identSoftwareVersion.0`.
- D5 sysObjectID: LibreNMS matches `1.3.6.1.4.1.4115.1.8`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arris-cm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arris-c3.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arris-c4.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/arris-apex.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/arris-d5.yaml

## Thomson SpeedTouch

- PEN: 2863, Thomson Inc.
- sysDescr pattern: LibreNMS matches `TG585v7`, `SpeedTouch `, or regex `^ST`.
- Model: LibreNMS parses sysDescr with regex ` (?<hardware>\S+)`.
- Serial OID: the SpeedTouch discovery file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/speedtouch.yaml

## Hanwha older cameras

- PEN: 36849, Hanwha Vision Co., Ltd.
- sysObjectID: LibreNMS ipolis detection matches prefix `1.3.6.1.4.1.36849.1.2.`. The stored Hanwha index already records that prefix as a web-documented sysObjectID. Newer products use `1.3.6.1.4.1.36849.1.9`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ipolis.yaml
- Source: OID/H/Hanwha Vision/OIDS.csv

## Morningstar PWM

- PEN: 33333, Morningstar Corporation.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.33333` and requires ProStar PWM or TriStar `subModel` to contain `PWM`.
- Model OID: ProStar PWM `subModel` `1.3.6.1.4.1.33333.6.1`. TriStar `subModel` `1.3.6.1.4.1.33333.8.1`. `snmptranslate` resolved ProStar instance `.0`.
- Serial OID: ProStar PWM `serialNumber` `1.3.6.1.4.1.33333.6.2`. TriStar `serialNumber` `1.3.6.1.4.1.33333.8.2`. `snmptranslate` resolved instance `.0`.
- Firmware OID: ProStar PWM `deviceVersion` `1.3.6.1.4.1.33333.6.3`. TriStar `deviceVersion` `1.3.6.1.4.1.33333.8.3`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/morningstar-pwm.yaml
- Source: OID/M/Morningstar/OIDS.csv

## SAF Integra-E

- PEN: 7571, SAF tehnika.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.7571.100.1.1.7.9`.
- Model OID: `integraEsysDeviceProductModel` `1.3.6.1.4.1.7571.100.1.1.7.9.4.13`. Device type `integraEsysDeviceType` is `.4.11`. LibreNMS also parses sysDescr with `Prod: (?<hardware>[A-Za-z-_]+);Vers: (?<version>[0-9.]+);.*;S\/N: (?<serial>[0-9]+)`.
- Serial OID: `integraEsysDeviceSerial` `1.3.6.1.4.1.7571.100.1.1.7.9.4.12`. `snmptranslate` resolved instance `.0`.
- Firmware: LibreNMS discovery uses the sysDescr version capture. A dedicated Integra-E firmware scalar was not named in the identity group checked.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/saf-integra-e.yaml
- Source: S/SAF Tehnika/SAF-INTEGRAE-MIB.mib

## ZyXEL USG and AC

- PEN: 890, ZyXEL Communications Corp.
- USG sysObjectID: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` with sysDescr regex `^USG`.
- USG model OID: `sysProductModel` `1.3.6.1.4.1.890.1.15.3.1.11`. `snmptranslate` resolved instance `.0`.
- USG serial OID: `sysProductSerialNumber` `1.3.6.1.4.1.890.1.15.3.1.12`. `snmptranslate` resolved instance `.0`.
- USG firmware OID: `sysSwVersionString` `1.3.6.1.4.1.890.1.15.3.1.6`. `snmptranslate` resolved instance `.0`.
- AC sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.890` with sysDescr regex `^AC`.
- AC hardware OID: `sysHWVersion` `1.3.6.1.4.1.890.1.2.1.1.2`. `snmptranslate` resolved instance `.0`.
- AC firmware OID: `sysRasFWVersion` `1.3.6.1.4.1.890.1.2.1.1.1`. `snmptranslate` resolved instance `.0`.
- AC serial: LibreNMS discovery reads `1.3.6.1.4.1.890.1.2.1.1.10.0`. The stored ZYXEL-PRESTIGE-MIB names that object `sysReset`, an INTEGER used to reset the unit. Do not treat that OID as a confirmed serial without a live walk.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zyxelusg.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zyxelac.yaml
- Source: OID/Z/ZyXEL/OIDS.csv

## Pliant CrewCom and Clear-Com FreeSpeak II

- Pliant Technologies CrewCom: the CRT and CCU manuals describe CrewNet over Cat 5e or fiber and CrewWare management. Those manuals do not mention SNMP. PEN 58899 is Pliant.io, Inc., which was not treated as Pliant Technologies.
- Clear-Com FreeSpeak II Base Station: the January 2026 datasheet lists HTTP on TCP port 80 for CCM management and does not list SNMP. CCM documentation lists REST and WebSocket interfaces. The datasheet MAC prefix is `00:0e:98`.
- Source: https://plianttechnologies.com/wp-content/uploads/2023/05/CRT_MANUAL_D0000216.pdf
- Source: https://www.clearcom.com/DownloadCenter/datasheets/FreeSpeakII/FSII-BASE-II_FreeSpeakII_Base_II_Datasheet.pdf
- Source: https://www.clearcom.com/Admin/Resources/ccm-for-freespeak-ii

## ServiceNow use

Classify FiberHome switches on prefix `1.3.6.1.4.1.3807.1.` and read `msppDevSerialNum.0`. Classify FibroLAN MetroStar on `1.3.6.1.4.1.4467.100.100.10` and read the module serial column. Classify Gude ESB on `1.3.6.1.4.1.28507.66` or `.67` and do not expect a private serial object from the stored MIBs. Classify Raritan EMX on `1.3.6.1.4.1.13742.8` and read `model.0` and `firmwareVersion.0`. Classify SiteBoss 360 on `1.3.6.1.4.1.3052.23.3.2` and read `sysAMSerialNumber.0`. Classify Teldat on prefix `1.3.6.1.4.1.2007.` and read `telAdminStatusSystemNumSerie.0`. Classify ZyXEL USG on net-snmp plus sysDescr `USG` and read `sysProductSerialNumber.0`. Treat Pliant CrewCom and Clear-Com FreeSpeak II as negative SNMP findings from the sources checked.
