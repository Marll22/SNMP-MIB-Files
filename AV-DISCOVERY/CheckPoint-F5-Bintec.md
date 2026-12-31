# Check Point, F5, and Bintec

SNMP identification notes for ServiceNow Discovery. Check Point and F5 modules and OID indexes are already stored.

## Check Point GAiA

- PEN: 2620, Check Point Software Technologies.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.2620.1.6.123.1` and `1.3.6.1.4.1.2620.1.1`. A second rule matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10` when `osName.0` contains `Gaia`.
- Model OID: `svnApplianceProductName` `1.3.6.1.4.1.2620.1.6.16.7`. LibreNMS reads instance `.0`.
- Serial OID: `svnApplianceSerialNumber` `1.3.6.1.4.1.2620.1.6.16.3`. LibreNMS reads instance `.0`.
- Firmware OID: `svnVersion` `1.3.6.1.4.1.2620.1.6.4.1`. LibreNMS reads instance `.0`.
- Notes: Check Point firewalls are used on AV and broadcast networks. Check Point modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/gaia.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/gaia.yaml
- Source: OID/C/Check Point/OIDS.csv

## F5 BIG-IP

- PEN: 3375, F5 Networks.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.3375.2.1`.
- Model OID: `sysPlatformInfoMarketingName` `1.3.6.1.4.1.3375.2.1.3.5.2`. LibreNMS reads instance `.0`.
- Serial OID: `sysGeneralChassisSerialNum` `1.3.6.1.4.1.3375.2.1.3.3.3`. LibreNMS reads instance `.0`.
- Firmware OID: `sysProductVersion` `1.3.6.1.4.1.3375.2.1.4.2`. LibreNMS reads instance `.0`.
- Notes: F5 load balancers are used in front of AV and broadcast services. F5 modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/f5.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/f5.yaml
- Source: OID/F/F5/OIDS.csv

## Bintec

- PEN: 272, BinTec Communications GmbH.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.272.4.201.82.78.79.48` and `1.3.6.1.4.1.272.4.201.83.82.49.48`.
- sysDescr pattern: LibreNMS discovery regex captures the full sysDescr.
- Notes: No private serial OID was recorded in the LibreNMS discovery definition.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/bintec-smart.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/bintec-smart.yaml

## ServiceNow use

Classify Check Point on the documented sysObjectIDs, or on net-snmp plus `osName` containing `Gaia`, then read `svnApplianceSerialNumber`. Classify F5 on `1.3.6.1.4.1.3375.2.1` and read `sysGeneralChassisSerialNum`. Classify Bintec on the documented sysObjectIDs.
