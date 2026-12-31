# Enterasys, Cabletron, and Extreme Networks

SNMP identification notes for ServiceNow Discovery. Enterasys, Cabletron, and Extreme OID indexes are already stored.

## Enterasys

- PEN: 5624, Enterasys Networks. IANA also lists 52 as Enterasys Networks Inc.
- sysObjectID: LibreNMS matches `1.3.6.1.4.1.5624.2.1`. A second rule matches sysDescr `Enterasys Networks`.
- sysDescr pattern: LibreNMS discovery regex `(?<hardware>\S+) Rev (?<version>\S+)`.
- Serial OID: container serial `contTypeSerialNumber` `1.3.6.1.4.1.52.4.1.1.9.1.5`. Wireless controller serial `rbtwsSerialNumber` `1.3.6.1.4.1.52.4.15.1.4.2.1.1`.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/enterasys.yaml

## Cabletron

- PEN: the stored Cabletron index uses enterprise 52, which IANA lists as Enterasys Networks Inc.
- Serial OID: ELH100 serial column `serialNumber` `1.3.6.1.4.1.52.259.10.3.2.2.2.1.2`.
- Notes: Cabletron and Enterasys share PEN 52 in the stored indexes. Classify with sysDescr as well as the enterprise number.
- Source: OID/C/Cabletron/OIDS.csv

## Extreme Networks

- PEN: 1916, Extreme Networks.
- sysObjectID: LibreNMS ExtremeWare detection matches prefix `1.3.6.1.4.1.1916.2` with sysDescr `Release_Master`.
- sysDescr pattern: LibreNMS discovery regex `^(?<hardware>\S+) - Version (?<version>\S+)`.
- Serial OID: `extremeSystemID` `1.3.6.1.4.1.1916.1.1.1.16`. The MIB describes this as the Summit switch system ID.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/extremeware.yaml
- Source: E/Extreme Networks/EXTREME-SYSTEM-MIB.mib

## ServiceNow use

Classify Enterasys on sysObjectID `1.3.6.1.4.1.5624.2.1` or sysDescr `Enterasys Networks`, then read `contTypeSerialNumber`. Classify ExtremeWare on the documented sysObjectID prefix and read `extremeSystemID`. Treat PEN 52 as shared by Cabletron and Enterasys indexes.
