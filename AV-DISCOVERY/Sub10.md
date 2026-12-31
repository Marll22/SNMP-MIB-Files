# Sub10 Systems

SNMP identification notes for ServiceNow Discovery. The MIB files were already stored under `S/Sub10` before this search.

## Liberator wireless Ethernet bridges

- PEN: 39003, Sub10 Systems Ltd.
- sysObjectID: LibreNMS detection matches `1.3.6.1.4.1.39003`
- sysDescr pattern: LibreNMS discovery uses `/(?<hardware>(Liberator[ -])?\S+)$/`
- Serial OID: `sub10UnitLclHWSerialNumber` `1.3.6.1.4.1.39003.3.1.1.4`. Remote unit serial is `sub10UnitRmtHWSerialNumber` `.3.1.2.7`.
- Firmware OID: `sub10UnitLclFirmwareVersion` `1.3.6.1.4.1.39003.3.1.1.11`. Remote firmware is `sub10UnitRmtFirmwareVersion` `.3.1.2.8`. Legacy V320 firmware is `terminalFirmwareversion` `.2.21`.
- Other useful OIDs: local terminal name `sub10UnitLclTerminalName`
- SNMP versions: not restated in this pass
- Notes: Repository already stores `S/Sub10/SUB10SYSTEMS-MIB.mib` and `OID/S/Sub10/OIDS.csv`. This note records the LibreNMS discovery values. No MIB file was added. Sub10 radios are used for wireless Ethernet and video backhaul.
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_detection/sub10.yaml
- Source: https://github.com/librenms/librenms/blob/master/resources/definitions/os_discovery/sub10.yaml
- Source: S/Sub10/SUB10SYSTEMS-MIB.mib

## ServiceNow use

Classify on sysObjectID prefix `1.3.6.1.4.1.39003`. Read local serial and firmware from the unit status scalars. Use the hardware capture from sysDescr when the product name is present.
