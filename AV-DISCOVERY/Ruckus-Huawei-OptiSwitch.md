# Ruckus, Huawei VRP, ADVA OptiSwitch, and Optical Access

SNMP identification notes for ServiceNow Discovery. Ruckus, Huawei, NBASE, and Optical Access OID indexes are already stored. Pull request #14 changes the Alcatel OID index, so this branch does not change Alcatel files.

## Ruckus ZoneDirector

- PEN: 25053.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.25053.3.1.5` and requires `ruckusZDSystemModel.0` to start with `ZD` or `zd`.
- Model OID: `ruckusZDSystemModel` `1.3.6.1.4.1.25053.1.2.1.1.1.1.9`. LibreNMS reads instance `.0`.
- Serial OID: `ruckusZDSystemSerialNumber` `1.3.6.1.4.1.25053.1.2.1.1.1.1.15`. LibreNMS reads instance `.0`.
- Firmware OID: `ruckusZDSystemVersion` `1.3.6.1.4.1.25053.1.2.1.1.1.1.18`. LibreNMS reads instance `.0`.
- Notes: ZoneDirector controllers are used for venue wireless. The stored Ruckus OID index also contains Brocade objects.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/ruckuswireless.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/ruckuswireless.yaml

## Huawei VRP

- PEN: 2011, HUAWEI Technology Co.,Ltd.
- sysDescr pattern: LibreNMS matches `VRP (R) Software`, `VRP Software Version`, `Software Version VRP`, and `Versatile Routing Platform Software`.
- YunShan OS: LibreNMS matches sysDescr `Huawei YunShan OS` with sysObjectID `1.3.6.1.4.1.2011.2.39.213`.
- Serial OID: LibreNMS VRP discovery uses the ENTITY-MIB chassis fallback when a private serial is not defined. Probe `entPhysicalSerialNum` `1.3.6.1.2.1.47.1.1.1.1.11`.
- Other useful OIDs: entity temperature column `hwEntityTemperature` `1.3.6.1.4.1.2011.5.25.31.1.1.1.1.11`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/vrp.yaml

## ADVA OptiSwitch

- sysObjectID: LibreNMS matches `1.3.6.1.4.1.629.22`.
- PEN: 629. IANA lists NBASE Switch Communication. LibreNMS labels the OS ADVA OptiSwitch.
- sysDescr pattern: LibreNMS discovery regex `(?<hardware>.+) Ver\. (?<version>[^)]+\))`.
- Serial OID: LibreNMS reads `1.3.6.1.4.1.629.1.50.16.4.3.2.0`.
- Other useful OIDs: ambient temperature `1.3.6.1.4.1.629.1.50.11.1.13.1`. SFP receive power uses Optical Access PEN 6926 object `1.3.6.1.4.1.6926.1.18.1.1.3.1.7`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/adva_xg300.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/adva_xg300.yaml

## Optical Access

- PEN: 6926, Optical Access Inc.
- Other useful OIDs: SFP temperature `1.3.6.1.4.1.6926.1.18.1.1.3.1.3`. Transmit power `1.3.6.1.4.1.6926.1.18.1.1.3.1.6`. Receive power `1.3.6.1.4.1.6926.1.18.1.1.3.1.7`.
- Serial OID: not defined in the stored Optical Access index.
- Source: OID/O/Optical Access/OIDS.csv

## ServiceNow use

Classify ZoneDirector on sysObjectID `1.3.6.1.4.1.25053.3.1.5` and a model string starting with ZD, then read the serial and version objects. Classify Huawei VRP from the sysDescr patterns and read ENTITY-MIB serial when populated. Classify ADVA OptiSwitch on `1.3.6.1.4.1.629.22` and read serial `1.3.6.1.4.1.629.1.50.16.4.3.2.0`.
