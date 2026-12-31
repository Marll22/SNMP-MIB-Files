# SAF Integra follow-ups, SmartZone, Hikvision cameras, and venue discovery notes

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates the Gude EPC 8025 MIB and OID index, so this branch does not change those files.

## SAF Integra-B, Integra-W, Integra-X, and CFM

- PEN: 7571, SAF tehnika.
- Integra-B sysObjectID: LibreNMS matches `1.3.6.1.4.1.7571.100.1.1.7.1` with sysDescr `Prod: Integra;`.
- Integra-B serial OID: `integraBsysDeviceSerial` `1.3.6.1.4.1.7571.100.1.1.7.1.4.12`. `snmptranslate` resolved instance `.0`.
- Integra-B model OID: `integraBsysDeviceProductModel` `1.3.6.1.4.1.7571.100.1.1.7.1.4.13`.
- Integra-W sysObjectID: LibreNMS matches `1.3.6.1.4.1.7571.100.1.1.7.2`. Discovery parses sysDescr with `Prod: (?<hardware>[A-Za-z-_]+);Vers: (?<version>[0-9.]+-(mux|esw));.*;S\/N: (?<serial>[0-9]+)`. The stored Integra-W MIB does not define a device serial scalar.
- Integra-X sysObjectID: LibreNMS matches `1.3.6.1.4.1.7571.100.1.1.7.10` with sysDescr `Prod: Integra-X;`.
- Integra-X serial OID: `integraXsysDeviceSerial` `1.3.6.1.4.1.7571.100.1.1.7.10.4.12`.
- Integra-X model OID: `integraXsysDeviceProductModel` `1.3.6.1.4.1.7571.100.1.1.7.10.4.13`.
- CFM sysObjectID: LibreNMS matches `1.3.6.1.4.1.7571.100.1.1.2.22`. The CFM discovery file does not name serial, model, or firmware objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/saf-integra-b.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/saf-integra-w.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/saf-cfm.yaml

## Hikvision cameras

- PEN: 39165, Hikvision Digital Technology Co., Ltd.
- Classification: LibreNMS matches an empty sysObjectID when `deviceType.0` `1.3.6.1.4.1.39165.1.1.0` contains `-`.
- Model OID: `deviceType` `1.3.6.1.4.1.39165.1.1`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `softwVersion` `1.3.6.1.4.1.39165.1.3`.
- MAC OID: `macAddr` `1.3.6.1.4.1.39165.1.4`.
- Serial: the stored HIK-DEVICE-MIB index does not list a serial scalar. The older HIKVISION-MIB says `hikEntityIndex` is the serial on a DVR.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hikvision-cam.yaml
- Source: OID/H/Hikvision/OIDS.csv

## HWg STE2

- PEN: 21796, HW group s.r.o.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.21796.4.9`, excluding sysDescr `WLD2`.
- Firmware: LibreNMS parses sysDescr with `(?<hardware>.*),\s+fw:(?<version>.*)?`.
- Sensor serial column: `sensSN` `1.3.6.1.4.1.21796.4.9.3.1.6`. This is the sensor serial, not a confirmed chassis serial.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hwg-ste2.yaml
- Source: OID/H/HW Group/OIDS.csv

## Grandstream GWN76 access points

- PEN: 42397.
- Classification: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` when `1.3.6.1.4.1.42397.1.1.2.1.0` starts with `GWN76`.
- The earlier GWN access-point row already records model, firmware, and MAC objects. A serial object was not named there.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/grandstream-ap.yaml

## Microsens G6

- PEN: 3181, MICROSENS GmbH & Co. KG.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3181.10.6`.
- Model OID: `factoryArticleNumber` `1.3.6.1.4.1.3181.10.6.1.32.1`. LibreNMS reads instance `.0`.
- Serial OID: `factorySerialNumber` `1.3.6.1.4.1.3181.10.6.1.32.2`. LibreNMS reads instance `.0`.
- Firmware OID: `firmwareRunningVersion` `1.3.6.1.4.1.3181.10.6.1.30.106.1.2`. `snmptranslate` resolved instance `.0`. The earlier Microsens row recorded `agentFirmware` `1.3.6.1.4.1.3181.10.3.2.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/microsens-g6.yaml

## Motorola DOCSIS cable modem

- PEN: 1166, General Instrument.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1166.1.450.12.2`.
- sysDescr: LibreNMS parses `SW_REV` and `MODEL`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/motorola-cm.yaml

## WTI MPC

- PEN: 2634, Western Telematic, Inc.
- Classification: LibreNMS matches net-snmp `1.3.6.1.4.1.8072.3.2.10` when `environmentUnitName.1` is present.
- Model OID: `environmentUnitName` `1.3.6.1.4.1.2634.3.200.10.1.2`. LibreNMS detection reads instance `.1`.
- Serial: the stored WTI-MPC-MIB does not define `environmentSerialNumber`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wti-mpc.yaml
- Source: OID/W/WTI/OIDS.csv

## ZyXEL ZyWALL

- PEN: 890, ZyXEL Communications Corp.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.890.1.6` or `1.3.6.1.4.1.890.1.15`, excluding sysDescr prefixes `NWA`, `WBE`, `XGS`, and `NXC`.
- Model OID: `sysProductModel` `1.3.6.1.4.1.890.1.15.3.1.11`.
- Serial OID: `sysProductSerialNumber` `1.3.6.1.4.1.890.1.15.3.1.12`.
- Firmware OID: `sysSwVersionString` `1.3.6.1.4.1.890.1.15.3.1.6`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/zywall.yaml

## Solid Optics EDFAMUX

- PEN: 51628, Solid Optics.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.51628`.
- Serial: the stored SO-MUX-MIB does not define a serial object. Pre-amp receive power column is `1.3.6.1.4.1.51628.1.2.1.3`.
- SNMP versions: the EDFAMUX manual says the unit uses SNMPv2c.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edfamux.yaml
- Source: OID/S/Solid Optics/OIDS.csv

## Ruckus SmartZone

- PEN: 25053, Ruckus Wireless.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.25053.3.1.11.1` and virtual SmartZone `1.3.6.1.4.1.25053.3.1.10`.
- Serial OID: `ruckusSZSystemStatsSerialNumber` `1.3.6.1.4.1.25053.1.4.1.1.1.15.13`. `snmptranslate` resolved that object from the LibreNMS module. The stored index does not list this object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ruckuswireless-sz.yaml
- Source: R/Ruckus/RUCKUS-SZ-SYSTEM-MIB.mib

## Raisecom ROS

- PEN: 8886.
- Classification: LibreNMS matches sysObjectID `1.3.6.1.4.1.8886` when `rosMgmtRosVersion.0` is present.
- Model OID: `rosMgmtProductVersion` `1.3.6.1.4.1.8886.60.131.1.1.6`.
- Serial OID: `rosMgmtSerialNumber` `1.3.6.1.4.1.8886.60.131.1.1.4`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `rosMgmtRosVersion` `1.3.6.1.4.1.8886.60.131.1.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/raisecom-ros.yaml

## Gude Expert Power Control sysObjectIDs

- PEN: 28507.
- LibreNMS gude-epc detection matches sysObjectIDs including `1.3.6.1.4.1.28507.68` for EPC 1104, `.77` for EPC 8021, and `.81` for EPC 8031.
- Serial examples already cataloged: `epc1104SerialNumber` `1.3.6.1.4.1.28507.68.1.1.2.5`, `epc8021SerialNumber` `1.3.6.1.4.1.28507.77.1.1.2.5`, `epc8031SerialNumber` `1.3.6.1.4.1.28507.81.1.1.2.5`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gude-epc.yaml

## Optelian, Audix, MIPRO, HelixNet, and Mentor RG

- Optelian: IANA lists PEN 24022 as Optelian Access Networks Corp. No public Optelian MIB or sysObjectID was found in this pass. oid-base notes that optelian.com was not responding in March 2024.
- Audix: Novacore devices use the NDC JSON-RPC API on UDP port 8069 and mDNS name `_audix-ndcp._udp.local`. The NDC document checked does not mention SNMP. Analog AP41/AP42 manuals checked do not document a network agent.
- MIPRO: ACT receivers use ACT-BUS over RJ-11. MES-100 converts that bus to an HTML5 web interface. The product pages checked do not mention SNMP. No MIPRO PEN was found in the IANA file checked.
- Clear-Com HelixNet: the Ethernet module datasheet lists HTTP on TCP port 80 and does not list SNMP. The September 2024 IP guide lists the same management port.
- Clear-Com Mentor RG: the Solution Finder page says Mentor RG supports SNMP and that read, write, and trap community are `trilogy_RG`. Numeric OIDs were not published on that page.
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers
- Source: https://audixusa.com/cdn/shop/files/audix-ndc-protocol-and-api-v1.2.2.pdf?v=330205233967293724
- Source: https://www.mipro.com.tw/en/product/accessories/control-interface-solutions/MES-100
- Source: https://www.clearcom.com/DownloadCenter/datasheets/HelixNet/HelixNet-EthernetModule_Datasheet.pdf
- Source: https://clear-com.atlassian.net/wiki/spaces/SF/pages/4373020693/Mentor+Mentor+RG+SNMP

## ServiceNow use

Classify Integra-B on `1.3.6.1.4.1.7571.100.1.1.7.1` and read `integraBsysDeviceSerial.0`. Classify Hikvision cameras when sysObjectID is empty and `deviceType.0` contains `-`. Classify SmartZone on the SmartZone sysObjectIDs and confirm `ruckusSZSystemStatsSerialNumber` on a walk. Classify ZyWALL on the ZyXEL sysObjectIDs after excluding the access-point and controller sysDescr prefixes, then read `sysProductSerialNumber.0`. Treat Optelian, Audix, MIPRO, and HelixNet as findings without a public SNMP MIB in the sources checked.
