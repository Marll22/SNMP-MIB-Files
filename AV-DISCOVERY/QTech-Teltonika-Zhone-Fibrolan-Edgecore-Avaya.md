# QTech, Teltonika, Zhone, FibroLAN, Edgecore, and Avaya IP Office

SNMP identification notes for ServiceNow Discovery. Modules and OID indexes named here are already stored.

## QTech

- PEN: 27514.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.27514.`.
- sysDescr pattern: LibreNMS discovery regex extracts hardware, software version, and optional serial from sysDescr text containing `SoftWare Version` and optional `Serial No.:` or `Device serial number`.
- Serial OID: `msppDevSerialNum` `1.3.6.1.4.1.27514.1.8012.2.1.39`.
- Notes: QTech modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/qtech.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/qtech.yaml
- Source: OID/Q/QTech/OIDS.csv

## Teltonika RutOS

- PEN: 48690.
- sysObjectID: LibreNMS RUT9 detection matches generic net-snmp `1.3.6.1.4.1.8072.3.2.10`, sysDescr `Teltonika`, and `FirmwareVersion` `1.3.6.1.4.1.48690.2.14` starting with `RUT9XX`.
- Model OID: `ProductCode` `1.3.6.1.4.1.48690.1.8` in stored `TELTONIKA-MIB`. Newer modules use `productCode` `1.3.6.1.4.1.48690.1.3`.
- Serial OID: newer modules use `serial` `1.3.6.1.4.1.48690.1.1`. `TELTONIKA-RUT2-MIB` uses `rut2Serial` at the same OID. `TELTONIKA-MIB` names `ModemSerial` `1.3.6.1.4.1.48690.1.5`, which is the modem serial.
- Firmware OID: `FirmwareVersion` `1.3.6.1.4.1.48690.2.14`. Newer modules use `fwVersion` `1.3.6.1.4.1.48690.1.6`.
- Notes: Teltonika cellular routers are used for temporary venue and broadcast links. Teltonika modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/rutos.yaml
- Source: OID/T/Teltonika/OIDS.csv

## Zhone MXK

- PEN: 5504.
- sysObjectID: LibreNMS matches prefixes `1.3.6.1.4.1.5504.1.7.` and `1.3.6.1.4.1.5504.1.8.`.
- Serial OID: shelf serial column `shelfMonitorSerialNumber` `1.3.6.1.4.1.5504.3.2.1.1.2`. Backplane serial column `shelfBkplaneSerialNumber` `1.3.6.1.4.1.5504.3.2.1.1.4`. Card serial column `cardSerialNumber` `1.3.6.1.4.1.5504.3.2.5.1.6`.
- Notes: Zhone modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/slms.yaml
- Source: OID/Z/Zhone/OIDS.csv

## FibroLAN Falcon

- PEN: 4467.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.4467.1000.`.
- Serial OID: LibreNMS reads ENTITY-MIB `entPhysicalSerialNum.1` and rejects values that start with `System MAC`.
- Firmware OID: LibreNMS reads LLDP `lldpLocSysDesc` `1.0.8802.1.1.2.1.3.4.0`.
- Other useful OIDs: SFP serial column `flSfpSerialNumber` `1.3.6.1.4.1.4467.1000.50.1.1.1.3`. SFP receive power column `flSfpRxPower` `1.3.6.1.4.1.4467.1000.50.1.2.1.1`.
- Notes: FibroLAN modules and the OID index are already stored.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/fibrolan-falcon.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/fibrolan-falcon.yaml
- Source: OID/F/Fibrolan/OIDS.csv

## Edgecore

- PEN: 259.
- sysObjectID: LibreNMS matches the documented EdgeCOS sysObjectIDs, including `1.3.6.1.4.1.259.10.1.45` and `1.3.6.1.4.1.259.6.10.94`. A second rule matches sysDescr regex `^SONiC Software Version: SONiC\.Edgecore`.
- Serial OID: `swSerialNumber` column, for example ECS4610-24F `1.3.6.1.4.1.259.10.1.5.1.1.3.1.10` and ES3528MO `1.3.6.1.4.1.259.6.10.94.1.1.3.1.10`.
- Notes: Edgecore modules and OID indexes are stored under `E/Edgecore` and `E/EdgeCOS`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/edgecos.yaml
- Source: OID/E/EdgeCOS/OIDS.csv
- Source: OID/E/Edgecore/OIDS.csv

## Avaya IP Office

- PEN: 6889.
- sysObjectID: LibreNMS matches prefix `1.3.6.1.4.1.6889.`.
- Model OID: LibreNMS reads ENTITY-MIB `entPhysicalDescr.1`.
- Serial OID: probe ENTITY-MIB `entPhysicalSerialNum`.
- Notes: Avaya IP Office is a voice platform used with AV rooms. LibreNMS uses the Nortel MIB directory for this OS.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/avaya-ipo.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/avaya-ipo.yaml

## ServiceNow use

Classify QTech on prefix `1.3.6.1.4.1.27514` and read `msppDevSerialNum`. Classify Teltonika only after the firmware string matches, then read the module serial object. Classify Zhone MXK on the documented prefixes and read the shelf serial column. Classify FibroLAN on prefix `1.3.6.1.4.1.4467.1000` and read ENTITY-MIB serial after rejecting a MAC address. Classify Edgecore on the documented sysObjectIDs and read `swSerialNumber`. Classify Avaya IP Office on prefix `1.3.6.1.4.1.6889` and read ENTITY-MIB description and serial.
