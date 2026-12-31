# Padtec, Transmode, Cambium, Aviat, and ADVA follow-ups

SNMP identification notes for ServiceNow Discovery. Padtec, Transmode, Cambium, Aviat, and ADVA MIB files named here are already stored. Pull request #14 adds `OID/P/Padtec/OIDS.csv`, so this branch does not add or change that index.

## Padtec LightPad and MetroPad

- PEN: 14846, Padtec Optical Components and Systems.
- Module root: stored `P/Padtec/METROPAD3.mib` defines `metropad3` at `1.3.6.1.4.1.14846.3`. A published Observium copy uses the same module name. The downloaded copy is longer than the stored file. This branch left the stored file unchanged.
- Model OID: board model column `boardModel` `1.3.6.1.4.1.14846.3.2.1.4`.
- Serial OID: board serial column `boardSerial` `1.3.6.1.4.1.14846.3.2.1.3`. The MIB syntax is Integer32.
- Firmware OID: board version column `boardVersion` `1.3.6.1.4.1.14846.3.2.1.9`. Network management server version `serverVersion` `1.3.6.1.4.1.14846.3.6.4`.
- Other useful OIDs: alarm start notification `1.3.6.1.4.1.14846.3.7`.
- sysObjectID: not published in the sources checked.
- Source: P/Padtec/METROPAD3.mib
- Source: https://mibs.observium.org/mib/METROPAD3/
- Source: http://shakti.parvati.it/observium/mibs/padtec/METROPAD3

## Transmode

- PEN: 11857. IANA lists Nokia, formerly Transmode Systems AB.
- sysObjectID: BMC Discovery records NMB 6003 as `1.3.6.1.4.1.11857.1`. The stored module root `system1100` is the same OID.
- Model OID: `trmListProductNumber` column `1.3.6.1.4.1.11857.1.2.1.1.1.4`.
- Serial OID: `trmListSerialNumber` column `1.3.6.1.4.1.11857.1.2.1.1.1.7`.
- Firmware OID: `trmListSwVersion` column `1.3.6.1.4.1.11857.1.2.1.1.1.10`.
- Notes: `TRANSMODE1100.mib` and its OID index are already stored. BMC also records an Embedded Node Manager sysObjectID of `1.3.6.1.4.1.8708`, which is the Lumentis/Infinera XTM enterprise number, not 11857.
- Source: OID/T/Transmode Systems AB/OIDS.csv
- Source: https://docs.bmc.com/xwiki/bin/view/IT-Operations-Management/Discovery/BMC-Discovery/Configipedia/What-you-can-discover/Supported-SNMP-Devices/Transmode/

## Cambium PTP 650 and PTP 670

- PEN: 17713, Cambium Networks.
- PTP 650 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.7`.
- PTP 650 model OID: `productName` `1.3.6.1.4.1.17713.7.8.3`. Hardware discovery also reads `masterSlaveMode.0` `1.3.6.1.4.1.17713.7.5.5` and `hardwareVersion.0` `1.3.6.1.4.1.17713.7.19.2`.
- PTP 650 serial OID: `licenseUnitSerialNumber` `1.3.6.1.4.1.17713.7.8.13`.
- PTP 650 firmware OID: `softwareVersion` `1.3.6.1.4.1.17713.7.19.1`. LibreNMS also parses `Version` from sysDescr.
- PTP 670 sysObjectID: LibreNMS matches `1.3.6.1.4.1.17713.11`.
- PTP 670 model OID: `productName` `1.3.6.1.4.1.17713.11.8.3`. Hardware discovery reads `masterSlaveMode.0` `1.3.6.1.4.1.17713.11.5.5` and `hardwareVersion.0` `1.3.6.1.4.1.17713.11.19.2`.
- PTP 670 serial OID: `deviceESN` `1.3.6.1.4.1.17713.11.28.2`. License serial `licenseUnitSerialNumber` `1.3.6.1.4.1.17713.11.8.13`.
- PTP 670 MAC OID: `deviceMACAddress` `1.3.6.1.4.1.17713.11.28.1`.
- PTP 670 firmware OID: LibreNMS discovery regex `Version (?<version>\S+)` on sysDescr. A LibreNMS test record used sysDescr `Cambium PTP 50670 PTP Wireless Ethernet Bridge, Version 50670-02-00`.
- Notes: Cambium PTP modules and `OID/C/Cambium/OIDS.csv` are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ptp650.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ptp670.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ptp670.yaml

## Aviat WTM

- PEN: 2509.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2509.11.1.1.7`, `.8`, `.9`, `.10`, `.12`, `.13`, `.14`, and `.15`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalModelName.2` `1.3.6.1.2.1.47.1.1.1.1.13.2`.
- Serial OID: LibreNMS reads `entPhysicalSerialNum.2` `1.3.6.1.2.1.47.1.1.1.1.11.2`.
- Firmware OID: LibreNMS reads `entPhysicalSoftwareRev.2` `1.3.6.1.2.1.47.1.1.1.1.10.2`.
- Notes: Aviat WTM modules are already stored. A LibreNMS report says the WTM SNMP agent can fail after about 10 to 15 consecutive requests, so Discovery should keep the identification probe small.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/aviat-wtm.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/aviat-wtm.yaml
- Source: https://github.com/librenms/librenms/pull/11654

## ADVA FSP 3000 R7 and OSA

- FSP 3000 R7 sysObjectID: LibreNMS matches `1.3.6.1.4.1.2544.1.11.1.1`.
- R7 model OID: LibreNMS reads `inventoryUnitName.33619968` `1.3.6.1.4.1.2544.2.5.5.1.1.1.33619968` and `inventoryHardwareRev.33619968`.
- R7 serial OID: `inventorySerialNum.33619968` `1.3.6.1.4.1.2544.2.5.5.1.1.6.33619968`.
- R7 firmware OID: `swVersionActiveApplSw.100737280` `1.3.6.1.4.1.2544.2.4.1.1.1.100737280`.
- OSA sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.5551.3`. IANA lists 5551 as Oscilloquartz, S.A.
- OSA serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1`.
- OSA firmware OID: LibreNMS reads `entPhysicalSoftwareRev.1`.
- OSA model OID: LibreNMS reads `entPhysicalName.1` and `entPhysicalHardwareRev.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva_fsp3kr7.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva_fsp3kr7.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva-osa.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva-osa.yaml

## Ciena service delivery switches

- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6141.1` or `1.3.6.1.4.1.1271.1`.
- PEN: 6141 is World Wide Packets. 1271 is Ciena Corporation.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ciena-sds.yaml

## ServiceNow use

Classify Padtec boards from PEN 14846 and read `boardSerial` and `boardModel`. Classify Transmode NMB 6003 on `1.3.6.1.4.1.11857.1` and walk the subrack list for serial and software version. Classify PTP 650 on `1.3.6.1.4.1.17713.7` and PTP 670 on `1.3.6.1.4.1.17713.11`. Classify Aviat WTM on the product sysObjectIDs above and read ENTITY-MIB instance 2. Classify FSP 3000 R7 on `1.3.6.1.4.1.2544.1.11.1.1`. Classify OSA on PEN 5551, not on ADVA PEN 2544.
