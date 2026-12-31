# EnGenius access points and switches

SNMP identification notes for ServiceNow Discovery. Pull request #14 adds EnGenius switch MIBs, the ECW AP MIB, and the related OID indexes. This branch does not add those files.

## Access points

- PEN: 14125. IANA lists SENAO INTERNATIONAL CO., Ltd.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.14125.100.1.3` and `1.3.6.1.4.1.14125.101.1.3`. A second rule matches sysObjectID `1.3.6.1.4.1.14125` with sysDescr `Wireless Access Point`. A third rule matches net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10` with the same sysDescr.
- Model OID: indoor AP `entSysModel` `1.3.6.1.4.1.14125.100.1.3`. EOR7550 `entSysModel` `1.3.6.1.4.1.14125.101.1.3`. Private MIB `modelName` `1.3.6.1.4.1.14125.2.1.1.5`.
- Serial OID: indoor AP `entSN` `1.3.6.1.4.1.14125.100.1.7`. EOR7550 `entSN` `1.3.6.1.4.1.14125.101.1.7`. ECW serial `serial_number` `1.3.6.1.4.1.14125.9.1.1.2`.
- Firmware OID: indoor AP `entAppVersion` `1.3.6.1.4.1.14125.100.1.9`. ECW firmware `firmware_version` `1.3.6.1.4.1.14125.9.1.1.1`.
- Notes: LibreNMS detection uses `entSysModel` numeric values as sysObjectID matches. Classify on the sysObjectID and confirm the serial object.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/engenius.yaml
- Source: pull request #14 `OID/S/Senao/OIDS.csv`

## Switches

- PEN: 44194 in the EnGenius switch MIB index.
- Firmware OID: ECS1112FP `issFirmwareVersion` `1.3.6.1.4.1.44194.14.1.6.99.1.1.3`. Other ECS models use the same object name under different product arcs, including ECS1008P `1.3.6.1.4.1.44194.14.1.12.99.1.1.3`.
- Serial OID: a chassis serial object was not confirmed in the index excerpt checked.
- Source: pull request #14 `OID/E/EnGenius/OIDS.csv`

## ServiceNow use

Classify EnGenius access points on PEN 14125 and read `entSN` or ECW `serial_number`. Do not classify an access point on PEN 8072 alone. Classify EnGenius switches on PEN 44194 and read `issFirmwareVersion` for the matching product arc.
