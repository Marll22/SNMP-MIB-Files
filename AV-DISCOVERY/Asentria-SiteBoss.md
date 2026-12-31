# Asentria SiteBoss

SNMP identification notes for ServiceNow Discovery. Pull request #14 updates `A/Asentria/SITEBOSS-550-STD-MIB.mib` and `OID/A/Asentria/OIDS.csv`, so this branch does not add or change those files. Numeric OIDs below come from the pull request #14 index and from LibreNMS detection and discovery files.

## SiteBoss

- PEN: 3052, Asentria Corporation.
- sysObjectID: LibreNMS matches SiteBoss 550 `1.3.6.1.4.1.3052.10`, SiteBoss 530 `1.3.6.1.4.1.3052.12`, SiteBoss 571 `1.3.6.1.4.1.3052.14`, SiteBoss 572 `1.3.6.1.4.1.3052.20`, and SiteBoss 360 `1.3.6.1.4.1.3052.23.3.2`.
- sysDescr pattern: LibreNMS discovery regex `/(?<hardware>SiteBoss \S+) (?<version>.*)/`.
- Model OID: pull request #14 index records `sysAMProduct` `1.3.6.1.4.1.3052.10.2.16.15.2` on SiteBoss 550, `1.3.6.1.4.1.3052.14.2.16.15.2` on SiteBoss 571, and `1.3.6.1.4.1.3052.20.2.16.15.2` on SiteBoss 572. LibreNMS discovery uses the sysDescr hardware capture.
- Serial OID: LibreNMS reads `1.3.6.1.4.1.3052.14.2.16.15.3.0` on SiteBoss 571 and `1.3.6.1.4.1.3052.20.2.16.15.3.0` on SiteBoss 572. The pull request #14 index names those objects `sysAMSerialNumber`. SiteBoss 550 `sysAMSerialNumber` is `1.3.6.1.4.1.3052.10.2.16.15.3`. SiteBoss 570 `sysAMSerialNumber` is `1.3.6.1.4.1.3052.8.2.16.15.3`.
- Firmware OID: LibreNMS discovery uses the sysDescr version capture. Pull request #14 index records `sysAMSoftwareVersion` `1.3.6.1.4.1.3052.14.2.16.15.5` on SiteBoss 571.
- Name OID: LibreNMS reads `siteName.0`. Pull request #14 index records SiteBoss 550 `siteName` `1.3.6.1.4.1.3052.10.3.1` and SiteBoss 530 `siteName` `1.3.6.1.4.1.3052.12.3.1`.
- Notes: SiteBoss units monitor remote sites. Older DataLink serial `serialnumber` is `1.3.6.1.4.1.3052.1.2.5.6` on the main-branch Asentria index.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/siteboss550.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/siteboss550.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/siteboss571.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/siteboss572.yaml
- Source: pull request #14 `OID/A/Asentria/OIDS.csv`

## ServiceNow use

Classify SiteBoss on the documented sysObjectID values and parse sysDescr for model and version. Read `sysAMSerialNumber.0` on SiteBoss 550, 571, and 572.
