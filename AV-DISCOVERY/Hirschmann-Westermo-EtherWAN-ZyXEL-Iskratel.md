# Hirschmann, Westermo, EtherWAN, ZyXEL, and Iskratel

SNMP identification notes for ServiceNow Discovery. Pull request #14 changes Westermo MIB files and the Westermo OID index, so this branch does not change those files.

## Hirschmann

- PEN: 248.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.248.14.10`.
- Model OID: `hmPNIOOrderID` `1.3.6.1.4.1.248.14.2.16.1.4`. LibreNMS reads instance `.0`. Fallback column `hmSysGroupDescription` `1.3.6.1.4.1.248.14.1.1.9.1.3` instance `.1`.
- Serial OID: `hmSysGroupSerialNum` `1.3.6.1.4.1.248.14.1.1.9.1.10`. LibreNMS reads instance `.1`.
- Firmware OID: `hmPNIOSoftwareRelease` `1.3.6.1.4.1.248.14.2.16.1.6`. Fallback `hmSysVersion` `1.3.6.1.4.1.248.14.1.1.2`. LibreNMS reads instance `.0`.
- Other useful OIDs: SFP receive power column `hmSfpRxPowerdBm` `1.3.6.1.4.1.248.14.1.1.13.1.35`.
- Notes: Hirschmann modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/hirschmann.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/hirschmann.yaml
- Source: OID/H/Hirschmann/OIDS.csv

## Westermo WeOS

- PEN: 16177.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.16177`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalModelName` instance `.5` on Wolverine and DDW-225, and `entPhysicalName` instance `.3` on Lynx.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum` instance `.5` on Wolverine and DDW-225, and instance `.3` on Lynx. Stored Lynx MIB serial is `serialNumber` `1.3.6.1.4.1.16177.1.2.1.6`.
- Firmware OID: LibreNMS discovery uses `sysDescr`.
- Notes: Westermo industrial switches are used in venue and transport plants. This branch does not change Westermo files because pull request #14 updated them.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/weos.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/weos.yaml

## EtherWAN

- PEN: 2736.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.2736.`.
- sysDescr pattern: LibreNMS discovery regexes `/(?<hardware>.*?), Firmware rev: (?<version>[\d.]+)/` and `/ (?<hardware>(\w+ )+Managed Switch)/`.
- Notes: No private serial OID was recorded in the LibreNMS discovery definition. Probe ENTITY-MIB serial when populated.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/etherwan.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/etherwan.yaml

## ZyXEL Ethernet switches

- PEN: 890.
- sysObjectID: LibreNMS ZyNOS matches `1.3.6.1.4.1.890` with sysDescr starting `ES`, `GS`, `GES`, `MES`, `MGS`, `XS`, `XGS`, or `ZyXEL`.
- Model OID: `sysProductModel` `1.3.6.1.4.1.890.1.15.3.1.11` in stored `ZYXEL-ES-COMMON`.
- Serial OID: `sysProductSerialNumber` `1.3.6.1.4.1.890.1.15.3.1.12`. Older product MIBs use `sysSerialNumber`, for example ES3124 `1.3.6.1.4.1.890.1.5.8.12.1.10`.
- Firmware OID: `sysSwVersionString` `1.3.6.1.4.1.890.1.15.3.1.6`.
- Notes: ZyXEL modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zynos.yaml
- Source: OID/Z/ZyXEL/OIDS.csv

## Iskratel Lumia

- PEN: 1332. LibreNMS uses mib directory `kontron`.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.1332.1.1.1.10.`.
- Serial OID: board serial column `msanBoardSerialNr` `1.3.6.1.4.1.1332.1.1.5.1.2.1.1.6`. Chassis serial column `msanShMCChassisSerialNumber` `1.3.6.1.4.1.1332.1.1.5.3.33.36.1.4`.
- Firmware OID: `msanSwSteerVersion` `1.3.6.1.4.1.1332.1.1.5.1.3.1`. LibreNMS reads instance `.0`.
- Notes: Iskratel modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/iskratel-lumia.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/iskratel-lumia.yaml
- Source: OID/I/Iskratel/OIDS.csv

## ServiceNow use

Classify Hirschmann on sysObjectID `1.3.6.1.4.1.248.14.10` and read `hmSysGroupSerialNum.1`. Classify Westermo on `1.3.6.1.4.1.16177` and read the ENTITY-MIB serial instance documented for that platform. Classify EtherWAN on prefix `1.3.6.1.4.1.2736` and parse sysDescr. Classify ZyXEL switches on PEN 890 plus the documented sysDescr prefixes and read `sysProductSerialNumber`. Classify Iskratel Lumia on prefix `1.3.6.1.4.1.1332.1.1.1.10` and read `msanSwSteerVersion` and the board or chassis serial.
