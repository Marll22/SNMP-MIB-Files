# Rohde XX8000, Arris DSR, Cisco satellite, Eltex MES, and venue follow-ups

SNMP identification notes for ServiceNow Discovery. Numeric OIDs are from stored modules, LibreNMS discovery files, and `snmptranslate` where noted. Pull request #14 updates MikroTik, D-Link, Planet, Cambium, and Cisco product files, so this branch does not change those files. The stored Arris DSR4410MD MIB header restricts redistribution, so that module was not modified.

## Rohde & Schwarz XX8000 transmitters

- PEN: 2566, ROHDE & SCHWARZ GmbH & Co.KG.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2566.127.1.2.`.
- Serial OID: `serialNumber` `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.2`. `snmptranslate` resolved instance `.0`.
- Firmware OID: `versionNumberSW` `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.4`. `snmptranslate` resolved instance `.0`. Software ident `identNumberSW` is `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.3`.
- Hardware OID: `identNumberHW` `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.5`. Hardware version `versionNumberHW` is `1.3.6.1.4.1.2566.127.1.2.167.1.1.1.6`.
- Other useful OIDs: LibreNMS polls exciter frequency `cmdExcFrequency` `1.3.6.1.4.1.2566.127.1.2.167.4.1.1.1.64`, forward power `.4.1.2.5`, and reflected power `.4.1.2.6`.
- Model: LibreNMS uses the full sysDescr string as hardware.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rs.yaml
- Source: R/RS/RS-XX8000-COMMON-MIB.mib

## Arris DSR4410MD satellite receiver

- PEN: 1166, General Instrument.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1166.1.621`.
- Model OID: `identUnitModel` `1.3.6.1.4.1.1166.1.621.14.2`. `snmptranslate` resolved instance `.0`.
- Serial OID: LibreNMS reads `unitAddress` `1.3.6.1.4.1.1166.1.621.9.1.1` instance `.0`. The stored MIB names that object unit address. Confirm on a walk before treating it as a chassis serial.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.1166.1.621.9.2.3`. `snmptranslate` resolved instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/arris-dsr4410md.yaml
- Source: A/Arris/DSR4410MD-MIB.mib

## Cisco satellite receiver

- PEN: 1429, Scientific-Atlanta, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.1429.2.2.6.5`. Stored `CISCO-DMN-DSG-ROOT-MIB` names that node `ciscoDSGProducts.5`.
- Firmware OID: `dlAboutCurrentVer` `1.3.6.1.4.1.1429.2.2.5.1.1.1`. `snmptranslate` resolved instance `.0`.
- Hardware OID: `dlAboutProductId` `1.3.6.1.4.1.1429.2.2.5.1.1.4`. `snmptranslate` resolved instance `.0`.
- Serial OID: LibreNMS reads `pcbVersionSerialNum` `1.3.6.1.4.1.1429.2.2.5.42.2.1.1.6` instance `.1`. The earlier PowerVu row also records ABOUT-MIB `boardSerialNum` `1.3.6.1.4.1.1429.2.2.5.7.2.1.1.6`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscosat.yaml
- Notes: Pull request #14 updates some Cisco files. This branch does not change Cisco MIB or OID files.

## Cisco ME1200, SCE, and Services Ready Platform

- PEN: 9, ciscoSystems.
- ME1200 sysObjectID: LibreNMS matches `1.3.6.1.4.1.9.1.1899` and sysDescr `ME1200`. The detection file does not name a serial object.
- SCE sysDescr: LibreNMS matches `Cisco Service Control`. Version and hardware come from sysDescr regex `/Version (?<version>\S*).*HW version: (?<hardware>.*)/`.
- Services Ready Platform sysObjectID: LibreNMS matches `1.3.6.1.4.1.9.1.1157`. Serial is ENTITY-MIB `entPhysicalSerialNum.1`. Firmware is `entPhysicalSoftwareRev.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciscome1200.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscosce.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ciscosrp.yaml

## Eltex MES switches

- PEN: 35265, Eltex Enterprise, Ltd.
- MES21xx sysObjectID: LibreNMS matches `1.3.6.1.4.1.35265.1.24` (MES3124), `.43` (MES2124), `.52` (MES1124MB), `.154`, and `.143` (MES2408).
- MES23xx sysObjectID: LibreNMS matches a long list that includes `1.3.6.1.4.1.35265.1.76` (MES2324), `.80` (MES3324), `.81` (MES3324F), `.112` (MES2308R), and `.318` (MES2300D-24P).
- MES21xx and MES23xx serial OID: `rlPhdUnitGenParamSerialNum` `1.3.6.1.4.1.89.53.14.1.5`. LibreNMS reads instance `.1`. Model `rlPhdUnitGenParamModelName` is `.14.1.11`. Firmware `rlPhdUnitGenParamSoftwareVersion` is `.14.1.2`. IANA lists 89 as RND.
- MES24xx sysObjectID: LibreNMS matches `1.3.6.1.4.1.35265.1.158` (MES2408C AC), `.176` (MES2424B AC), `.217` (MES2424 AC), and `.250` (MES2448B AC).
- MES24xx serial OID: LibreNMS reads `1.3.6.1.4.1.2076.81.1.120` instance `.0`. The LibreNMS ARICENT-ISS-MIB names that object `issHardwareSerialNumber`. IANA lists 2076 as Future Software. Firmware is ENTITY-MIB `entPhysicalFirmwareRev.1`. Model is the first two sysDescr tokens.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eltex-mes24xx.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eltex-mes21xx.yaml

## Sonus / Ribbon GSX

- PEN: 2879, Sonus Networks, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2879.1.1.2`. The detection text is Ribbon GSX. The detection file does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sonus-gsx.yaml

## Alcoma MP and Grandstream UCM63xx

- Alcoma PEN: 12140. LibreNMS matches sysObjectID `1.3.6.1.4.1.12140.2`.
- Alcoma model OID: `alMPModel` `1.3.6.1.4.1.12140.2.2.9`. `snmptranslate` resolved instance `.0`.
- Alcoma serial OID: `alMPSerNumMW` `1.3.6.1.4.1.12140.2.3.11`. `snmptranslate` resolved instance `.0`.
- Alcoma firmware: LibreNMS reads `alMPVersionSW` `1.3.6.1.4.1.12140.2.2.10`. The stored index also records `alMPVerSwMW` `1.3.6.1.4.1.12140.2.3.10`.
- Grandstream UCM63xx: LibreNMS matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` when sysDescr matches `/^Linux UCM63\d/`.
- UCM model OID: `sProductType` `1.3.6.1.4.1.12581.2.2.1`. Hardware version `sHardwareVersion` is `.2.2.2`.
- UCM serial OID: `sSerialNumber` `1.3.6.1.4.1.12581.2.2.4`. Firmware `sFirmwareVersion` is `.2.2.3`. MAC `sLanMac` is `1.3.6.1.4.1.12581.2.3.2`. `snmptranslate` resolved the `.0` instances from the stored UCM MIB. IANA lists 12581 as Naruhodo Solutions.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/alcoma-almp.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/grandstream-ucm.yaml

## Cambium CMM4, Ericsson Traffic Node, and Trango Apex Plus

- CMM4: LibreNMS matches sysDescr `Cmm4` when `deviceType` `1.3.6.1.4.1.161.19.3.6.3.2` equals `CMM4`. `snmptranslate` resolved that object from the stored CMM4 MIB. IANA lists 161 as Motorola. The CMM4 discovery file does not name a serial object.
- Ericsson Traffic Node sysObjectID: LibreNMS matches `1.3.6.1.4.1.193.81.1.1.3`. Hardware is ENTITY-MIB `entPhysicalDescr.1`. Firmware `xfSwReleaseRevision` is `1.3.6.1.4.1.193.81.2.7.1.2.1.3`. `snmptranslate` resolved instance `.1`. The discovery file does not name a serial object.
- Apex Plus: LibreNMS matches sysDescr regex `/^ApexPlus.*/`. Firmware is `1.3.6.1.4.1.5454.1.80.1.1.2` instance `.0`. IANA lists 5454 as Trango Networks, LLC. `snmptranslate` did not resolve that numeric OID to one unique Apex object name. The Apex Lynx row already records the same firmware OID.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/cmm4.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ericsson-tn.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/apex-plus.yaml

## PLANET media-converter chassis, D-Link access points, and MikroTik SwOS

- PLANET MC1610MR sysObjectID: LibreNMS matches `1.3.6.1.4.1.10456.2.625`. The stored PLANET-MC1610MR-MIB is already in the repository. The discovery file does not name a serial object. Chassis power status is `1.3.6.1.4.1.10456.2.625.4`.
- D-Link access point sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.171.10.37.`. No D-Link AP discovery file names a serial object.
- MikroTik SwOS sysObjectID: LibreNMS matches `1.3.6.1.4.1.14988.2`. Serial `mtxrSerialNumber` is `1.3.6.1.4.1.14988.1.1.7.3`. Firmware `mtxrFirmwareVersion` is `1.3.6.1.4.1.14988.1.1.7.4`. `snmptranslate` resolved the `.0` instances. Hardware and version also come from sysDescr regex `/(?<hardware>.*)\sSwOS\s(?<version>.*)/`.
- Notes: Pull request #14 updates MikroTik, D-Link, and Planet files. This branch does not change them.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/planet-mc.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dlinkap.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/swos.yaml

## Eaton Matrix inverter and APC InRow

- Eaton Matrix sysObjectID: LibreNMS matches `1.3.6.1.4.1.935.10.2` or sysDescr `/^NMC for Matrix Inverter/`. IANA lists 935 as Phoenixtec Power Co., Ltd. PowerWalker and MegaTec rows already use that enterprise number.
- Matrix model OID: `matConName` `1.3.6.1.4.1.935.10.2.1.1.2`.
- Matrix serial OID: `matConSerialNum` `1.3.6.1.4.1.935.10.2.1.1.1`. `snmptranslate` resolved instance `.0` from the stored Eaton TELECOM-MIB.
- Matrix firmware OID: `matAgentSoftwareVerison` `1.3.6.1.4.1.935.10.2.1.1.5`. The stored object name keeps the Verison spelling.
- APC InRow sysObjectID: LibreNMS matches `1.3.6.1.4.1.318.1.3.14.5`. The InRow discovery file does not name a serial object. Inlet temperature is `airIRRCUnitStatusRackInletTempMetric` under `1.3.6.1.4.1.318.1.1.13.3.2.2.2.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eaton-matrix.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/apc-inrow.yaml

## Continental Electronics

- PEN: 48307, Continental Electronics.
- Notes: A 2015 HFCC presentation describes a TCP/IP remote control system for unattended transmitter operation. The sources checked in this pass did not publish a Continental SNMP MIB, sysObjectID, or numeric identity OID.
- Source: http://www.hfcc.org/doc/HFCC_REP_2015-008-B15-CEC_presentation.pdf
- Source: https://www.iana.org/assignments/enterprise-numbers/enterprise-numbers

## ServiceNow use

Classify XX8000 transmitters on the Rohde sysObjectID prefix and read `serialNumber` and `versionNumberSW`. Classify DSR4410MD receivers on `1.3.6.1.4.1.1166.1.621` and confirm whether `unitAddress` is the inventory serial. Classify Cisco satellite receivers on `1.3.6.1.4.1.1429.2.2.6.5`. Classify Eltex MES24xx switches on the four recorded sysObjectIDs and read `issHardwareSerialNumber`. Classify MES21xx and MES23xx switches on the RADLAN serial column under PEN 89. Classify Ribbon GSX on `1.3.6.1.4.1.2879.1.1.2`. Classify UCM63xx PBX units on the net-snmp sysObjectID plus the Linux UCM63 sysDescr pattern, then read `sSerialNumber`.
