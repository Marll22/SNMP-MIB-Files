# APC cPDU and ePDU, Dell UPS and rack PDU, HPE UPS, Eaton ATS, and related AV rack devices

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates `OID/D/Dell/OIDS.csv`, so this branch does not change that index. Numeric OIDs below are from the stored indexes and LibreNMS discovery files. Powersoft MIB recheck found no serial object in the stored `POWERSOFTMIB.mib`.

## APC cPDU

- PEN: 318, American Power Conversion Corp.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.318.1.1.32.1`.
- Model OID: `pduNamePlateModelNumber` column `1.3.6.1.4.1.318.1.1.32.1.2.1.10`. LibreNMS reads instance `.1`. The stored APC index records that column. LibreNMS also reads part number column `pduNamePlatePartNumber` `1.3.6.1.4.1.318.1.1.32.1.2.1.11` instance `.1`.
- Serial OID: `pduNamePlateSerialNumber` column `1.3.6.1.4.1.318.1.1.32.1.2.1.12`. LibreNMS reads instance `.1`.
- Firmware OID: `pduNamePlateFirmwareVersion` column `1.3.6.1.4.1.318.1.1.32.1.2.1.14`. LibreNMS reads instance `.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/apc-cpdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/apc-cpdu.yaml
- Source: `OID/A/APC/OIDS.csv`

## APC ePDU

- PEN: 318.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.318.1.3.4.9`. A second rule matches sysObjectID `1.3.6.1.4.1.0` when SNMP engine ID text equals `APC`.
- Model OID: `ePDUDeviceStatusModelNumber` column `1.3.6.1.4.1.318.1.1.30.2.1.1.4`. LibreNMS reads instance `.1`.
- Serial OID: `ePDUDeviceStatusSerialNumber` column `1.3.6.1.4.1.318.1.1.30.2.1.1.5`. LibreNMS reads instance `.1`.
- Firmware OID: `ePDUDeviceStatusVersion` column `1.3.6.1.4.1.318.1.1.30.2.1.1.3`. LibreNMS reads instance `.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/apc-epdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/apc-epdu.yaml

## Dell rack PDU

- PEN: 674, Dell Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.674.10903.200.3`.
- Model OID: LibreNMS combines `rPDUIdentModelNumberD.1` and `rPDUIdentHardwareRevD.1`. The stored Dell index records those columns at `1.3.6.1.4.1.674.10903.200.2.200.100.2.1.7` and `.1.4`.
- Serial OID: `rPDUIdentSerialNumberD` column `1.3.6.1.4.1.674.10903.200.2.200.100.2.1.8`. LibreNMS reads instance `.1`.
- Firmware OID: `rPDUIdentFirmwareRevD` column `1.3.6.1.4.1.674.10903.200.2.200.100.2.1.5`. LibreNMS reads instance `.1`.
- Notes: Pull request #14 updates the Dell OID index. This branch does not change that file.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dell-rpdu.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dell-rpdu.yaml

## Dell UPS

- PEN: 674.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.674.10902.2`.
- Model OID: `productIDDisplayName` `1.3.6.1.4.1.674.10902.2.100.1`. LibreNMS reads instance `.0`.
- Serial OID: `physicalIdentSerialNumber` `1.3.6.1.4.1.674.10902.2.120.1.2`. LibreNMS reads instance `.0`.
- Firmware OID: LibreNMS combines `productIDVersion.0` `1.3.6.1.4.1.674.10902.2.100.4` and `productIDBuildNumber.0` `1.3.6.1.4.1.674.10902.2.100.5`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/dell-ups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/dell-ups.yaml

## HPE UPS

- PEN: 232. IANA lists 232 as Compaq. LibreNMS labels the OS HP UPS.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.232.165.3`.
- Serial OID: `deviceSerialNumber` `1.3.6.1.4.1.232.165.1.2.7`. LibreNMS reads instance `.0`. The stored HP index records that object.
- Firmware OID: `deviceFirmwareVersion` `1.3.6.1.4.1.232.165.1.2.3`. LibreNMS reads instance `.0`.
- Model OID: the stored HP index records `deviceModel` `1.3.6.1.4.1.232.165.1.2.2`. LibreNMS discovery does not name that object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hpe-rtups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hpe-rtups.yaml

## Eaton ATS

- PEN: 534, Eaton Corporation.
- sysDescr pattern: LibreNMS matches sysDescr starting `Eaton ATS`.
- Model OID: `ats2IdentPartNumber` `1.3.6.1.4.1.534.10.2.1.6`. LibreNMS reads instance `.0`.
- Serial OID: `ats2IdentSerialNumber` `1.3.6.1.4.1.534.10.2.1.5`. LibreNMS reads instance `.0`.
- Firmware OID: `ats2IdentFWVersion` `1.3.6.1.4.1.534.10.2.1.3`. LibreNMS reads instance `.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/eaton-ats.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/eaton-ats.yaml

## Algcom DC UPS

- PEN: 49136.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.49136` and excludes `1.3.6.1.4.1.49136.100` and `1.3.6.1.4.1.49136.200`.
- Serial OID: LibreNMS discovery does not name a serial object. The stored Algcom index checked in this pass does not define a serial object.
- Other useful OIDs: DC output voltage `1.3.6.1.4.1.49136.1.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/algcom-dc-ups.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/algcom-dc-ups.yaml

## WebPower Smart II

- PEN: 2468, Ingrasys. LibreNMS labels the OS WebPower-smart2.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2468.1.2.1` with sysDescr `WebPower Smart II Card` or `USHA Smart II Card`.
- Model OID: LibreNMS combines UPS-MIB manufacturer and model.
- Serial OID: LibreNMS discovery reads UPS-MIB `upsIdentAgentSoftwareVersion.0` and captures `SN` followed by digits. The stored Ingrasys index also records `upsIdentGroupUpsSerialNumber` `1.3.6.1.4.1.2468.1.2.1.1.1.7`.
- Firmware OID: LibreNMS captures the version from UPS-MIB `upsIdentAgentSoftwareVersion.0`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/webpower-smart2.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/webpower-smart2.yaml

## BladeShelter PDU

- PEN: 42610, Powertek Limited. LibreNMS labels the OS BladeShelter PDU by PowerTek.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.42610.1.4.4`.
- Serial OID: the stored BladeShelter index records `pduIdentSerialNumber` `1.3.6.1.4.1.42610.1.4.4.1.1.2`.
- Firmware OID: the stored index records `pduIdentAgentSoftwareVersion` `1.3.6.1.4.1.42610.1.4.4.1.1.1`.
- Notes: LibreNMS discovery does not name model, serial, or firmware objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ts-bspdu.yaml
- Source: `OID/B/BladeShelter/OIDS.csv`

## Minkels RMS

- sysDescr pattern: LibreNMS matches sysDescr `8VD-X20`.
- Model OID: LibreNMS discovery regex `/(?<hardware>SP\d+)/` on sysDescr.
- Serial OID: LibreNMS discovery does not name a serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/minkelsrms.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/minkelsrms.yaml

## Ashly FX serial command

- Serial command: the Ashly FX API documents `GET SYSTEM.DEVICE.SERIAL` on TCP 7621. The published example returns `2122023201X00031`.
- Model and firmware commands: `SYSTEM.DEVICE.MODEL_NAME` and `SYSTEM.DEVICE.FIRMWARE`.
- Notes: No Ashly SNMP serial OID was published in the sources checked.
- Source: https://ashly.com/wp-content/uploads/2023/04/ashly_fx_series_api_protocol.pdf

## Audinate Dante Domain Manager

- PEN: 31682, Audinate Pty Ltd.
- Firmware OID: the stored Audinate index records `danteDomainMgrVersion` `1.3.6.1.4.1.31682.3.2.3.1.1`.
- Serial OID: the stored Dante Domain Manager MIB checked in this pass does not define a device serial object. Audinate support says the public MIBs monitor DDM version, license, service status, and domain health.
- Source: `OID/A/Audinate/OIDS.csv`
- Source: https://support.getdante.com/hc/en-gb/articles/5508261991327-MIBs-for-SNMP-Integration

## ServiceNow use

Classify APC cPDU on `1.3.6.1.4.1.318.1.1.32.1` and read `pduNamePlateSerialNumber.1`. Classify APC ePDU on `1.3.6.1.4.1.318.1.3.4.9` and read `ePDUDeviceStatusSerialNumber.1`. Classify Dell rack PDU on `1.3.6.1.4.1.674.10903.200.3` and read `rPDUIdentSerialNumberD.1`. Classify Dell UPS on `1.3.6.1.4.1.674.10902.2` and read `physicalIdentSerialNumber.0`. Classify HPE UPS on `1.3.6.1.4.1.232.165.3` and read `deviceSerialNumber.0`. Classify Eaton ATS from sysDescr `Eaton ATS` and read `ats2IdentSerialNumber.0`. For Ashly FX amplifiers, collect serial with `GET SYSTEM.DEVICE.SERIAL` when no SNMP serial OID is published.
