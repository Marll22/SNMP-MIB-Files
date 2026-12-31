# ZTE, NVT Phybridge, and Netonix

SNMP identification notes for ServiceNow Discovery. ZTE, NVT Phybridge, and Netonix OID indexes are already stored.

## ZTE ZXR10

- PEN: 3902, Zhongxing Telecom Co.,ltd. (abbr. ZTE).
- sysDescr pattern: LibreNMS matches `ZXR10`, `ZTE Ethernet Switch`, and `ZTE 5950`.
- Model OID: `zxr10SystemID` `1.3.6.1.4.1.3902.3.1.1`. LibreNMS discovery also parses the hardware name from sysDescr.
- Serial OID: `zxr10SystemserialNo` `1.3.6.1.4.1.3902.3.1.2`. Syntax is INTEGER. Shelf serial column `zxr10ShelfSerialNumber` `1.3.6.1.4.1.3902.3.6002.1.2.1.18`.
- Firmware OID: `zxr10SystemVersion` `1.3.6.1.4.1.3902.3.1.6`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/zxr10.yaml
- Source: OID/Z/ZTE/OIDS.csv

## NVT Phybridge

- PEN: 54743.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.54743.1.7` or net-snmp sysObjectID `1.3.6.1.4.1.8072.3.2.10`, together with sysDescr `Phybridge FLEX` or `FLEX-24 Switch`.
- Serial OID: not defined in the stored index.
- Notes: FLEX switches are used for AV and security device power and connectivity. Do not classify Phybridge on PEN 8072 alone.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/phybridge-flex.yaml

## Netonix

- PEN: 46242, Netonix.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.46242`.
- sysDescr pattern: LibreNMS discovery regex `Netonix (?<hardware>.*)`.
- Firmware OID: `firmwareVersion` `1.3.6.1.4.1.46242.1`. LibreNMS reads instance `.0`.
- Serial OID: not defined in the stored index.
- Other useful OIDs: fan speed `1.3.6.1.4.1.46242.2.1.2`. Temperature `1.3.6.1.4.1.46242.3.1.3`. Total power `1.3.6.1.4.1.46242.6`.
- Notes: Netonix PoE switches are used on wireless and AV sites.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/netonix.yaml

## ServiceNow use

Classify ZTE ZXR10 from the sysDescr patterns and read `zxr10SystemserialNo` or the shelf serial column. Classify NVT Phybridge only when sysDescr contains `Phybridge FLEX` or `FLEX-24 Switch`. Classify Netonix on PEN 46242 and read `firmwareVersion`.
