# Schleifenbauer, HPE iPDU, PLANET PDU, Socomec, PowerWalker, WTI power, RNX, and DigiPower

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates Schleifenbauer MIB and OID files, so this branch does not change those files. Other modules named here are already stored.

## Schleifenbauer

- LibreNMS PDU5 sysObjectID: `1.3.6.1.4.1.44568.1`. IANA lists 44568 as PDU5.
- Pull request #14 index PEN: 31034, Schleifenbauer Products BV.
- Serial OID: pull request #14 index records `serialNumber` `1.3.6.1.4.1.31034.2.3.6` and databus column `sdbDevIdSerialNumber` `1.3.6.1.4.1.31034.12.1.1.2.1.1.1.6`.
- Model OID: `productId` `1.3.6.1.4.1.31034.2.3.5`.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.31034.2.3.2`. The index types that object as Integer32.
- Notes: LibreNMS PDU5 discovery polls voltage and current and does not name model or serial objects. Confirm whether a live PDU5 agent uses PEN 44568 or 31034.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/schleifenbauer-pdu5.yaml
- Source: pull request #14 `OID/S/Schleifenbauer/OIDS.csv`

## HPE iPDU

- PEN: 232. IANA lists 232 as Compaq. LibreNMS labels the OS HPE iPDU.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.232.165.5`.
- Model OID: `mpduModel` column `1.3.6.1.4.1.232.165.5.1.2.1.3`. LibreNMS reads instance `.1`.
- Serial OID: `mpduSerialNumber` column `1.3.6.1.4.1.232.165.5.1.2.1.8`. LibreNMS reads instance `.1`.
- Firmware OID: stored `CPQPOWER-MIB` index records `mpduFirmwareVersion` `1.3.6.1.4.1.232.165.5.1.2.1.5`. LibreNMS discovery currently reads `mpduSerialNumber.1` for version as well as serial.
- Notes: `CPQPOWER-MIB` and the HP OID index are stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hpe-ipdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hpe-ipdu.yaml
- Source: OID/H/HP/OIDS.csv

## PLANET PDU

- PEN: 10456, PLANET Technology Corp.
- sysObjectID: LibreNMS matches regex `^\.1\.3\.6\.1\.4\.1\.10456$`.
- Model OID: `productModel` `1.3.6.1.4.1.10456.3.1.1`.
- Serial OID: `productSerialNumber` `1.3.6.1.4.1.10456.3.1.3`.
- Firmware OID: `productFirmwareVersion` `1.3.6.1.4.1.10456.3.1.4`. LibreNMS discovery also parses sysDescr.
- Notes: PLANET switch notes are on the PLANET managed-switch row. Pull request #14 changes PLANET switch files; this branch does not change them. The PLANET PDU index is already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/planet-pdu.yaml
- Source: OID/P/Planet/OIDS.csv

## Socomec UPS

- PEN: 4555, Socomec Sicon Ups.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.4555.1.1.7`.
- Model OID: `upsIdentModel` `1.3.6.1.4.1.4555.1.1.1.1.1.1`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS reads `upsIdentSerialNumber.0`. The stored index names `upsIdentUpsSerialNumber` `1.3.6.1.4.1.4555.1.1.1.1.1.4`.
- Firmware OID: LibreNMS reads `upsIdentAgentSoftwareVersion.0`. The stored index names `upsIdentUPSFirmwareVersion` `1.3.6.1.4.1.4555.1.1.1.1.1.2`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/socomec-ups.yaml
- Source: OID/S/Socomec/OIDS.csv

## PowerWalker UPS

- PEN: 935. IANA lists 935 as Phoenixtec Power Co., Ltd. LibreNMS labels the OS PowerWalker UPS.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.935.10`. A second rule matches sysDescr starting `Network Management Card for UPS`.
- Model OID: `upsEIdentityModel` `1.3.6.1.4.1.935.10.1.1.1.2`.
- Serial OID: `upsEIndentityUPSSerialNumber` `1.3.6.1.4.1.935.10.1.1.1.4`. The stored object name uses that spelling.
- Firmware OID: `upsEIdentityUPSFirmwareVerison` `1.3.6.1.4.1.935.10.1.1.1.3`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/powerwalker.yaml
- Source: OID/P/PowerWalker/OIDS.csv

## WTI power

- PEN: 2634, Western Telematic, Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2634.6`.
- Model OID: LibreNMS reads `environmentUnitName.1`. The WTI power index records that column as `1.3.6.1.4.1.2634.3.200.10.1.2`.
- Serial OID: the console index records `environmentSerialNumber` `1.3.6.1.4.1.2634.1.200.10.1.27`. The power MIB index checked here does not list that object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/wti-power.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/wti-power.yaml
- Source: OID/W/WTI/OIDS.csv

## RNX UPDU

- PEN: 55108, Riedo Networks Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.55108.1`.
- sysDescr pattern: LibreNMS parses `/RNX UPDU (?<hardware>\S+) \(\S+\), S\/N: (?<serial>\S+), Version (?<version>\S+)/`.
- Serial OID: stored index records `upduInfoSerialNumber` `1.3.6.1.4.1.55108.1.1.2` as Integer32. Prefer the sysDescr serial capture when the integer object is not a printable serial.
- Notes: `RNX-UPDU-MIB` is stored under `R/Riedo`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/rnx-updu.yaml
- Source: OID/R/Riedo/OIDS.csv

## DigiPower

- PEN: 17420, DigiPower Manufacturing Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.17420`.
- Model OID: `pdu01ModelNo` `1.3.6.1.4.1.17420.1.2.9.1.19`. LibreNMS reads instance `.0`.
- Serial OID: LibreNMS reads `devMAC.0` `1.3.6.1.4.1.17420.1.2.3`. The stored index names that object `devMAC`, so treat it as a MAC unless a walk shows a serial string.
- Firmware OID: `devVersion` `1.3.6.1.4.1.17420.1.2.4`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/digipower.yaml
- Source: OID/D/DigiPower/OIDS.csv

## ServiceNow use

Classify HPE iPDU on `1.3.6.1.4.1.232.165.5` and read `mpduSerialNumber.1` and `mpduFirmwareVersion.1`. Classify PLANET PDUs on sysObjectID `1.3.6.1.4.1.10456` and read `productSerialNumber`. Classify Socomec on `1.3.6.1.4.1.4555.1.1.7` and read `upsIdentUpsSerialNumber.0`. Classify PowerWalker on `1.3.6.1.4.1.935.10` and read `upsEIndentityUPSSerialNumber`. Classify RNX on `1.3.6.1.4.1.55108.1` and parse the sysDescr serial. Classify DigiPower on `1.3.6.1.4.1.17420` and read `pdu01ModelNo.0` and `devVersion.0`.
